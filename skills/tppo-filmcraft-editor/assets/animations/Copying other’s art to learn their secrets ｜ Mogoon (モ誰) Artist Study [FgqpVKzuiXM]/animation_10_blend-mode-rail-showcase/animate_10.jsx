var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
for (var i = 1; i <= 3; i++) {
  var tL = (i - 1) * (5/24);
  var tR = 8/24 + (i - 1) * (5/24);
  var lg = ["L_PILL_" + i, "L_TXT_" + i];
  var rg = ["R_PILL_" + i, "R_TXT_" + i];
  for (var a = 0; a < 2; a++) {
    var ll = comp.layer(lg[a]);
    if (ll) {
      var lp = ll.property("Position"); var lpv = lp.valueAtTime(0, false);
      lp.setValueAtTime(tL, [lpv[0] - 260, lpv[1]]);
      lp.setValueAtTime(tL + 8/24, lpv);
    }
    var rl = comp.layer(rg[a]);
    if (rl) {
      var rp = rl.property("Position"); var rpv = rp.valueAtTime(0, false);
      rp.setValueAtTime(tR, [rpv[0] + 260, rpv[1]]);
      rp.setValueAtTime(tR + 8/24, rpv);
    }
  }
}
writeLn("OK animation_10");
