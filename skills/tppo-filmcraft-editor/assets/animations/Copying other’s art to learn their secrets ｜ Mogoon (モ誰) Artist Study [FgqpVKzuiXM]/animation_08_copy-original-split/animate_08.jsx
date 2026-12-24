var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.8;
comp.frameRate = 24;
var sl = comp.layer("SIDE_COPY");
if (sl) { sl.property("Rotation").setValue(-90); }
var sr = comp.layer("SIDE_ORIG");
if (sr) { sr.property("Rotation").setValue(90); }
var p1 = comp.layer("PLACEHOLDER_01");
if (p1) {
  var a = p1.property("Position"); var av = a.valueAtTime(0, false);
  a.setValueAtTime(0, [av[0], av[1] - 420]); a.setValueAtTime(14/24, av);
}
var p2 = comp.layer("PLACEHOLDER_02");
if (p2) {
  var b = p2.property("Position"); var bv = b.valueAtTime(0, false);
  b.setValueAtTime(4/24, [bv[0], bv[1] + 420]); b.setValueAtTime(18/24, bv);
}
writeLn("OK animation_08");
