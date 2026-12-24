var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
var seq = [["PLACEHOLDER_01", 0, -140, 0], ["PLACEHOLDER_02", 8, 220, 0], ["PLACEHOLDER_03", 14, 220, 0], ["CAPTION_PILL", 20, 0, 80], ["CAPTION_TEXT", 20, 0, 80]];
for (var i = 0; i < seq.length; i++) {
  var l = comp.layer(seq[i][0]);
  if (!l) continue;
  var t0 = seq[i][1] / 24;
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(t0, [pv[0] + seq[i][2], pv[1] + seq[i][3]]);
  p.setValueAtTime(t0 + 10/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(t0, 0);
  o.setValueAtTime(t0 + 4/24, 100);
}
writeLn("OK animation_07");
