#!/usr/bin/env python3
"""Exact verification of declared scheduling counterexamples, not a physical model."""

from collections import deque
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


def graph(periods, lanes=1):
    """Age is slots since completion; completion at the deadline is allowed."""
    states = list(product(*(range(p) for p in periods)))
    actions = [a for k in range(lanes + 1)
               for a in combinations(range(len(periods)), k)]
    edges = {}
    for state in states:
        edges[state] = []
        for action in actions:
            target = tuple(0 if i in action else age + 1
                           for i, age in enumerate(state))
            if all(age < p for age, p in zip(target, periods)):
                edges[state].append((action, target))
    return edges


def viable_set(edges):
    """Greatest fixed point of states having at least one successor in the set."""
    live = set(edges)
    rounds = 0
    while True:
        reduced = {s for s in live if any(t in live for _, t in edges[s])}
        if reduced == live:
            return live, rounds
        live = reduced
        rounds += 1


def reachable_cycle(edges, initial):
    """Independent criterion: a directed cycle in the reachable subgraph.

    Use reachability followed by topological deletion of sources. The viability
    computation instead deletes sinks in the whole graph.
    """
    reach = {initial}
    queue = deque([initial])
    while queue:
        for _, target in edges[queue.popleft()]:
            if target not in reach:
                reach.add(target)
                queue.append(target)
    indegree = {s: 0 for s in reach}
    for s in reach:
        for _, target in edges[s]:
            indegree[target] += 1
    queue = deque(s for s in reach if indegree[s] == 0)
    removed = 0
    while queue:
        state = queue.popleft()
        removed += 1
        for _, target in edges[state]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return removed != len(reach)


def cycle_witness(edges, live, initial):
    if initial not in live:
        return None
    seen, actions = {}, []
    state = initial
    while state not in seen:
        seen[state] = len(actions)
        action, target = next((a, t) for a, t in edges[state] if t in live)
        actions.append(action)
        state = target
    split = seen[state]
    return actions[:split], actions[split:]


def circular_windows(periods, word, lanes=1):
    """Validate the infinite periodic word directly, without an age automaton."""
    if not word or any(len(set(a)) != len(a) or len(a) > lanes
                       or any(i not in range(len(periods)) for i in a)
                       for a in word):
        return False
    return all(any(i in word[(start + offset) % len(word)]
                   for offset in range(period))
               for i, period in enumerate(periods)
               for start in range(len(word)))


def longest_prefix_in_acyclic_graph(edges, initial):
    """Return a longest safe finite trace; only called after no cycle is found."""
    memo = {}

    def visit(state):
        if state not in memo:
            choices = [(action,) + visit(target) for action, target in edges[state]]
            memo[state] = max(choices, key=len, default=())
        return memo[state]

    return visit(initial)


def format_word(word):
    return [''.join(chr(65 + i) for i in action) or '-' for action in word]


def main():
    cases = [
        ('deadline_obstruction', (2, 3, 12), 1, False),
        ('equal_density_feasible', (2, 4, 6), 1, True),
        ('only_existing_services', (2, 3), 1, True),
        ('relax_B_deadline', (2, 4, 12), 1, True),
        ('independent_second_resource', (2, 3, 12), 2, True),
    ]
    reports = []
    for name, periods, lanes, expected in cases:
        edges = graph(periods, lanes)
        live, rounds = viable_set(edges)
        initial = (0,) * len(periods)
        for state in edges:
            assert reachable_cycle(edges, state) == (state in live), (name, state)
        assert (initial in live) == expected, name
        witness = cycle_witness(edges, live, initial)
        row = dict(name=name, periods=periods, lanes=lanes,
                   density=str(sum((Fraction(1, p) for p in periods), Fraction())),
                   states=len(edges), viable_states=len(live),
                   elimination_rounds=rounds, initially_fresh_viable=initial in live,
                   independent_cycle_agreement_all_states=True)
        if witness is not None:
            prefix, cycle = witness
            assert circular_windows(periods, cycle, lanes), name
            row.update(prefix=format_word(prefix), cycle=format_word(cycle),
                       cycle_independently_window_checked=True)
        else:
            assert not live, 'This study expects a globally acyclic negative case.'
            prefix = longest_prefix_in_acyclic_graph(edges, initial)
            row.update(longest_fresh_safe_prefix_slots=len(prefix),
                       longest_fresh_safe_prefix=format_word(prefix))
        reports.append(row)

    # Independent local proof check: C in the middle leaves no admissible triple.
    candidates = [w for w in product('ABC', repeat=3) if w[1] == 'C']
    admissible = [w for w in candidates
                  if 'A' in w[:2] and 'A' in w[1:] and 'B' in w]
    assert not admissible

    explicit = [
        ((2, 4, 6), [(0,), (1,), (0,), (2,)], 1, True),
        ((2, 4, 12), [(0,), (1,), (0,), (2,)], 1, True),
        ((2, 3, 12), [(0,), (1,), (0,), (2,)], 1, False),
        ((2, 3, 12), [(0, 2), (1,)], 2, True),
    ]
    for periods, word, lanes, expected in explicit:
        assert circular_windows(periods, word, lanes) == expected
    assert reports[0]['density'] == reports[1]['density'] == '11/12'
    result = dict(
        classification='exact finite mathematical verification; no empirical evidence',
        convention='completion at deadline allowed; fresh ages at t=0; idle permitted',
        cases=reports,
        local_three_slot_obstruction=dict(candidate_words=len(candidates), admissible=0),
        explicit_circular_window_controls=len(explicit),
        limitations=['No physical primitives, hazards, uncertainty or measured parameters.',
                     'Finite instances do not prove the all-M theorem; its proof is analytical.',
                     'The published uniform 5/6 theorem is not computationally reproduced.'])
    Path(__file__).with_name('results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
