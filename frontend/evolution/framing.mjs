// CSS pixels of the rendered stage. The loading image must use the exact
// same camera as the first oblique draw, including after an orientation change.
export function compactView(width,height){
  return width<650 && width/height<1.6;
}
