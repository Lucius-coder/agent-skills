var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.5;
comp.frameRate = 24;
var arr = comp.layer("ARROW_SHAFT");
if (arr) {
  var ao = arr.property("Opacity");
  ao.setValueAtTime(6/24, 0);
  ao.setValueAtTime(12/24, 100);
}
var cp = ["CALLOUT_PILL", "CALLOUT_TEXT"];
for (var i = 0; i < cp.length; i++) {
  var l = comp.layer(cp[i]);
  if (!l) continue;
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(8/24, [pv[0] + 180, pv[1]]);
  p.setValueAtTime(16/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(8/24, 0);
  o.setValueAtTime(12/24, 100);
}
writeLn("OK animation_05");
