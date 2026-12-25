
function findComp(name) {
  for (var i = 1; i <= app.project.numItems; i++) {
    var it = app.project.item(i);
    if (it && it.typeName === "Composition" && it.name === name) return it;
  }
  return null;
}
var main = findComp("scene-003");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(i) { return (i - 1) / FPS; }
  var SY = 2.25;
  var OFF = {1: [92.0, 92.0, 92.0, 92.0, 92.0, 92.0, 92.0, 92.0, 92.0, 90.0, 71.0, -15.0, -64.0, -103.0, -127.0, -147.0, -150.0, -152.0, -153.0, -153.0, -153.0, -153.0, -153.0, -153.0, -153.0, -153.0, -168.0], 2: [-7.0, -7.0, -7.0, -7.0, -7.0, -7.0, -1.0, 28.0, 70.0, 126.0, 191.0, 304.0, 330.0, 336.0, 336.0, 336.0, 336.0, 336.0, 336.0, 336.0, 336.0, 336.0, 336.0, 344.0, 355.0, 382.0, 382.0], 3: [70.0, 127.0, 78.0, 78.0, 73.0, 70.0, 70.0, 70.0, 70.0, 70.0, 70.0, 70.0, 70.0, 70.0, 36.0, 36.0, -94.0, -162.0, -250.0, -250.0, -265.0, -272.0, -272.0, -272.0, -272.0, -272.0, -272.0]};
  for (var n = 1; n <= 3; n++) {
    var pc = findComp("FEED_C" + n);
    if (!pc) { writeLn("ERR missing nested FEED_C" + n); continue; }
    var nl = pc.layer("CNT_C" + n);
    if (!nl) { writeLn("ERR missing CNT_C" + n); continue; }
    var np = nl.property("ADBE Transform Group").property("ADBE Position");
    var nb = np.valueAtTime(0, false);
    for (var j = 1; j <= 26; j++) {
      np.setValueAtTime(T(j), [nb[0], nb[1] + OFF[n][j] * SY, 0]);
    }
  }
  writeLn("OK scene-003 animation");
}
