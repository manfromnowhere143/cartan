select a.observation_id,a.proposal_id,a.target_name,a.ra,a.dec,a.exposure_duration,a.start_time_mjd,a.release_date,a.members_number,a.calibration_level,f.artifact_id,f.size_uncompr
from ehst.archive as a
join ehst.artifact as f on a.observation_id=f.observation_id
where a.instrument_name='ACS/WFC'
  and a.proposal_id='11586'
  and a.filter='F606W'
  and a.obs_type='HST'
  and f.archive_class='science'
  and f.artifact_id like '%_flc.fits'
order by a.start_time_mjd,a.observation_id,f.artifact_id
