var comp = app.project.activeItem || app.project.item(1);
comp.duration = 1.5;
comp.frameRate = 24;
var top = comp.layer("PLACEHOLDER_02");
if (top) {
  var p = top.property("Position"); var pv = p.valueAtTime(0, false);
  p.setValueAtTime(4/24, [pv[0] + 1920, pv[1] - 1080]);
  p.setValueAtTime(18/24, pv);
}
writeLn("OK animation_12");
