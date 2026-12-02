import sys,re
root=sys.argv[1]
def sub(path,old,new,count=1):
    p=root+'/'+path; s=open(p,encoding='utf-8').read()
    assert s.count(old)>=1, (path,old[:60])
    s=s.replace(old,new,count); open(p,'w',encoding='utf-8').write(s)
ino='firmware/RC_Multiswitch/RC_Multiswitch.ino'; web='firmware/RC_Multiswitch/webui.h'; mock='pruefstand/mock_multiswitch.js'
# --- ino: Quelle Master (100-107)
sub(ino,"    if (k < 88) return 3;\n    return 4;","    if (k < 88) return 3;\n    if (k < 100) return 4;\n    return 5;                       // VORSCHLAG Master/Slave: Master 1-8")
sub(ino,"    return k - 88 + 1;              // MKan2: Bit 1-8","    if (k < 100) return k - 88 + 1; // MKan2: Bit 1-8\n    return k - 100 + 1;             // Master: Bit 1-8")
sub(ino,"    else Ausgang_Kanal[x] = 88 + min(idx, (uint8_t)7);                  // MKan2: 88-95",
 "    else if (quelle == 4) Ausgang_Kanal[x] = 88 + min(idx, (uint8_t)7);  // MKan2: 88-95\n    else Ausgang_Kanal[x] = 100 + min(idx, (uint8_t)7);                 // Master: 100-107")
sub(ino,'"Einzelkanal;Kanal_L;Kanal_H;MKan1;MKan2"','"Einzelkanal;Kanal_L;Kanal_H;MKan1;MKan2;Master"')
sub(ino,"static constexpr uint8_t CRSF_PARAM_COUNT = 34;","static constexpr uint8_t CRSF_PARAM_COUNT = 37;   // VORSCHLAG: +3 Master/Slave")
sub(ino,"static void luaShowGlobalFolder(",
"""// VORSCHLAG Master/Slave (InterModuleSlaveSet 0x13, kompatibel zu W. Meier)
uint8_t g_ms_send = 0;      // 0 aus, 1 an
uint8_t g_ms_follow = 255;  // 255 aus, sonst Switch-Adresse des Masters
uint8_t g_ms_fail = 0;      // 0 halten, 1 aus, 2 wie Failsafe
uint8_t g_ms_state = 0;     // zuletzt empfangene Bits
uint32_t g_ms_age = 0;      // ms seit letztem Paket
static uint8_t luaGetMsSend(uint8_t)            { return g_ms_send; }
static void    luaSetMsSend(uint8_t, uint8_t v) { g_ms_send = v ? 1 : 0; nvsSave(); }
static uint8_t luaGetMsFollow(uint8_t)            { return g_ms_follow == 255 ? 0 : g_ms_follow + 1; }
static void    luaSetMsFollow(uint8_t, uint8_t v) { g_ms_follow = v ? v - 1 : 255; nvsSave(); }
static void luaViewMsInfo(uint8_t, LuaView& v, char* buf) {
    if (g_ms_follow == 255) { v.hidden = true; return; }
    if (g_ms_age > 3000) { snprintf(buf, LUA_VIEW_BUF, "Adr %d: kein Signal", g_ms_follow); }
    else { char b[9]; for (int i = 0; i < 8; i++) b[i] = (g_ms_state >> i) & 1 ? '1' : '0'; b[8] = 0;
           snprintf(buf, LUA_VIEW_BUF, "Adr %d: %s", g_ms_follow, b); }
    v.text = buf;
}
static void luaShowGlobalFolder(""")
sub(ino,"""    m.info(26, 2, "Platine", BOARD_VARIANT_NAMES[0]);   // v5.00: C3/S3 automatisch
#endif""","""    m.info(26, 2, "Platine", BOARD_VARIANT_NAMES[0]);   // v5.00: C3/S3 automatisch
#endif
    // VORSCHLAG Master/Slave: 3 Felder im Ordner Global
    m.select(35, 2, "Master senden", "Aus;An", luaGetMsSend, luaSetMsSend);
    m.select(36, 2, "Folgt Master", "Aus;Adr 0;Adr 1;Adr 2;Adr 3;Adr 4;Adr 5;Adr 6;Adr 7;Adr 8;Adr 9;Adr 10;Adr 11;Adr 12;Adr 13;Adr 14;Adr 15;Adr 16;Adr 17;Adr 18;Adr 19;Adr 20", luaGetMsFollow, luaSetMsFollow);
    m.info(37, 2, "Master-Status", "")->view = luaViewMsInfo;""")
# --- webui: card, JSON, kanal options
sub(web,"""    <!-- UART B/C (NEU v4.04)""","""    <!-- VORSCHLAG Master/Slave -->
    <div class="card">
      <div class="card-title">Master/Slave</div>
      <div class="row"><label>Master senden</label>
        <select id="sel-ms-send" onchange="onMsChange()"><option value="0">Aus</option><option value="1">An</option></select>
      </div>
      <div class="row"><label>Folgt Master</label>
        <select id="sel-ms-follow" onchange="onMsChange()"></select>
      </div>
      <div class="row" id="row-ms-fail"><label>Bei Master-Ausfall</label>
        <select id="sel-ms-fail" onchange="onMsChange()"><option value="0">Letzten Zustand halten</option><option value="1">Ausgänge aus</option><option value="2">Wie Failsafe</option></select>
      </div>
      <div class="mono" id="ms-status" style="font-size:12px;line-height:1.7;margin-top:4px"></div>
      <span style="color:var(--sub);font-size:12px;display:block;margin-top:6px">Master senden: dieses Modul meldet den Ein/Aus-Zustand seiner 8 Ausgänge an andere Module (auch Blinken). Folgt Master: Ausgänge mit der Quelle „Master“ übernehmen den Zustand des Moduls mit dieser Adresse. Kommt 3 s nichts, gilt „Bei Master-Ausfall“.</span>
    </div>

    <!-- UART B/C (NEU v4.04)""")
sub(web,"""        j += "\\"ek_gadr0\\":"    + String(EK_Gruppen_Adresse[0])   + ",";  // NEU V3.00""",
"""        j += "\\"ms_send\\":" + String(g_ms_send) + ",\\"ms_follow\\":" + String(g_ms_follow) + ",\\"ms_fail\\":" + String(g_ms_fail) + ",";  // VORSCHLAG
        j += "\\"ek_gadr0\\":"    + String(EK_Gruppen_Adresse[0])   + ",";  // NEU V3.00""")
sub(web,"extern int           EK_Gruppen_Adresse[2];","extern uint8_t g_ms_send, g_ms_follow, g_ms_fail, g_ms_state; extern uint32_t g_ms_age;   // VORSCHLAG\nextern int           EK_Gruppen_Adresse[2];")
sub(web,"""              {l:'MKan2',v:Array.from({length:8},(_,n)=>88+n)}];  // NEU V3.00""",
"""              {l:'MKan2',v:Array.from({length:8},(_,n)=>88+n)},   // NEU V3.00
              {l:'Master',v:Array.from({length:8},(_,n)=>100+n)}]; // VORSCHLAG Master/Slave""")
sub(web,"""  showBoard(d);
  fillFunkCfg(d);""","""  showBoard(d);
  showMs(d);        // VORSCHLAG Master/Slave
  fillFunkCfg(d);""")
sub(web,"""async function onBoardChange(){""","""// VORSCHLAG Master/Slave
function showMs(d){
  const f=$('sel-ms-follow');
  if(!f.options.length){ f.add(new Option('Aus','255')); for(let a=0;a<=20;a++) f.add(new Option('Adresse '+a,String(a))); }
  $('sel-ms-send').value=d.ms_send||0; f.value=d.ms_follow==null?255:d.ms_follow; $('sel-ms-fail').value=d.ms_fail||0;
  msRows();
}
function msRows(){ $('row-ms-fail').style.display=$('sel-ms-follow').value==='255'?'none':''; }
function showMsStatus(m){
  const el=$('ms-status'); if(!el||!m) return;
  let h='';
  if(m.send) h+=`Sendet als Adresse ${m.own}: ${m.out_bits} (zuletzt vor ${m.tx_ago} s)<br>`;
  if(m.follow!==255) h+=m.age_ms>3000?`<span style="color:var(--red)">Master ${m.follow}: kein Signal</span>`:`Master ${m.follow}: ${m.bits} (vor ${(m.age_ms/1000).toFixed(1)} s)`;
  el.innerHTML=h||'<span style="color:var(--sub)">Aus</span>';
}
async function onMsChange(){
  msRows();
  await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({ms_send:parseInt($('sel-ms-send').value),ms_follow:parseInt($('sel-ms-follow').value),ms_fail:parseInt($('sel-ms-fail').value)})});
}
async function onBoardChange(){""")
sub(web,"""  showFunkSummary(d.funk);   // NEU Funk""","""  showFunkSummary(d.funk);   // NEU Funk
  showMsStatus(d.ms);        // VORSCHLAG Master/Slave""")
# --- mock
sub(mock,"      led_rgb: true,","      led_rgb: true, ms_send: 1, ms_follow: 3, ms_fail: 0,")
sub(mock,"    j.funk_id = c.funk_id;","    j.ms_send = c.ms_send; j.ms_follow = c.ms_follow; j.ms_fail = c.ms_fail;\n    j.funk_id = c.funk_id;")
sub(mock,"      wifi_ap_active: apActive, funk: common.funkSummary() };",
"""      wifi_ap_active: apActive, funk: common.funkSummary(),
      ms: (function () { var bits = (Math.floor(t * 2) % 2) ? 0x25 : 0x05; var s = ''; for (var i = 0; i < 8; i++) s += (bits >> i) & 1; var ob = ''; for (var k = 0; k < 8; k++) ob += (ekData >> k) & 1;
        return { send: !!c.ms_send, own: c.modul_adress, out_bits: ob, tx_ago: (t % 1).toFixed(1), follow: c.ms_follow, bits: s, age_ms: c.ms_follow === 255 ? 0 : Math.round((t % 0.5) * 1000) }; })() };""")
sub(mock,"'board', 'funk_id', 'funk_ch', 'funk_pwr', 'funk_rate'];","'board', 'funk_id', 'funk_ch', 'funk_pwr', 'funk_rate', 'ms_send', 'ms_follow', 'ms_fail'];")
sub(mock,"k < 88 ? 3 : 4; }","k < 88 ? 3 : k < 100 ? 4 : 5; }")
sub(mock,"k < 88 ? k - 79 : k - 87; }","k < 88 ? k - 79 : k < 100 ? k - 87 : k - 99; }")
sub(mock,"80 + Math.min(i, 7), 88 + Math.min(i, 7)][qq]; }","80 + Math.min(i, 7), 88 + Math.min(i, 7), 100 + Math.min(i, 7)][qq]; }")
sub(mock,"      luaGetLedRgb: function () { return c.led_rgb ? 0 : 1; },","      luaGetMsSend: function () { return c.ms_send; }, luaGetMsFollow: function () { return c.ms_follow === 255 ? 0 : c.ms_follow + 1; },\n      luaGetLedRgb: function () { return c.led_rgb ? 0 : 1; },")
sub(mock,"      luaSetLedRgb: function (a, v) { c.led_rgb = v === 0; },","      luaSetMsSend: function (a, v) { c.ms_send = v ? 1 : 0; }, luaSetMsFollow: function (a, v) { c.ms_follow = v ? v - 1 : 255; },\n      luaSetLedRgb: function (a, v) { c.led_rgb = v === 0; },")
sub(mock,"      luaShowGlobalFolder: function (it, v) {","      luaViewMsInfo: function (it, v) { if (c.ms_follow === 255) { v.hidden = true; return; } v.text = 'Adr ' + c.ms_follow + ': ' + ((Math.floor(Date.now() / 500) % 2) ? '10100100' : '10100000'); },\n      luaShowGlobalFolder: function (it, v) {")
sub(mock,"var Q = ['Bit', 'Kanal_L', 'Kanal_H', 'MKan1 Bit', 'MKan2 Bit'];","var Q = ['Bit', 'Kanal_L', 'Kanal_H', 'MKan1 Bit', 'MKan2 Bit', 'Master Bit'];")
print("ok")
