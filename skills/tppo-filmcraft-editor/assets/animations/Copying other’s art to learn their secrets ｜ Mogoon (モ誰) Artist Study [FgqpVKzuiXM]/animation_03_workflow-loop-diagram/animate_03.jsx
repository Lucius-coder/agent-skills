var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.5;
comp.frameRate = 24;
var ring = comp.layer("LOOP_RING");
if (ring) {
  var ro = ring.property("Opacity");
  ro.setValueAtTime(0, 0);
  ro.setValueAtTime(10/24, 100);
}
for (var i = 1; i <= 7; i++) {
  var t0 = 4/24 + (i - 1) * (5/24);
  var t1 = t0 + (6/24);
  var t2 = t0 + (9/24);
  var grp = ["NODE_BG_" + i, "NODE_TX_" + i];
  for (var k = 0; k < grp.length; k++) {
    var l = comp.layer(grp[k]);
    if (!l) continue;
    var op = l.property("Opacity");
    op.setValueAtTime(t0, 0);
    op.setValueAtTime(t0 + (2/24), 100);
    var sc = l.property("Scale");
    var sv = sc.valueAtTime(0, false);
    sc.setValueAtTime(t0, [sv[0]*0.6, sv[1]*0.6]);
    sc.setValueAtTime(t1, [sv[0]*1.07, sv[1]*1.07]);
    sc.setValueAtTime(t2, sv);
  }
}
writeLn("OK animation_03");
