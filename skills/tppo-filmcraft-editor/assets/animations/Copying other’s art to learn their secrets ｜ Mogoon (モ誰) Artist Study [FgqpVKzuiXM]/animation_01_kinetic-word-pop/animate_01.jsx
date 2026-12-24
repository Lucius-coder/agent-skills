function easeOut(p, t, v1, v2) {
  p.setValueAtTime(t[0], v1);
  p.setValueAtTime(t[1], v2);
}
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.5;
comp.frameRate = 24;
var names = ["WORD_LINE_1", "WORD_LINE_2", "WORD_LINE_3", "WORD_LINE_4"];
for (var i = 0; i < names.length; i++) {
  var l = comp.layer(names[i]);
  if (!l) continue;
  var t0 = i * (6/24);
  var t1 = t0 + (5/24);
  var t2 = t0 + (8/24);
  var op = l.property("Opacity");
  op.setValueAtTime(t0, 0);
  op.setValueAtTime(t0 + (2/24), 100);
  var sc = l.property("Scale");
  var s0 = sc.valueAtTime(0, false);
  sc.setValueAtTime(t0, [s0[0]*1.22, s0[1]*1.22]);
  sc.setValueAtTime(t1, [s0[0]*0.97, s0[1]*0.97]);
  sc.setValueAtTime(t2, [s0[0], s0[1]]);
}
writeLn("OK animation_01");
