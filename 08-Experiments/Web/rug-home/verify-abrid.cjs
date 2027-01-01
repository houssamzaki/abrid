const assert = require("node:assert/strict");
const {spawn} = require("node:child_process");
const fs = require("node:fs/promises");
const {resolve} = require("node:path");
const {tmpdir} = require("node:os");
const {pathToFileURL} = require("node:url");
const {setTimeout: delay} = require("node:timers/promises");

async function verify() {
  const profile = await fs.mkdtemp(resolve(tmpdir(), "abrid-edge-"));
  const edge = spawn("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    ["--headless=new", "--no-first-run", "--disable-gpu", "--remote-debugging-port=0",
      "--user-data-dir=" + profile, "about:blank"], {stdio:"ignore", windowsHide:true});
  let socket;
  try {
    let port;
    for (let i = 0; i < 60 && !port; i++) {
      port = await fs.readFile(resolve(profile,"DevToolsActivePort"), "utf8")
        .then(value => value.trim().split(/\s/)[0], () => null);
      if (!port) await delay(120);
    }
    assert.ok(port, "Edge DevTools port");
    const tabs = await fetch("http://127.0.0.1:" + port + "/json/list").then(r => r.json());
    socket = new WebSocket(tabs.find(tab => tab.type === "page").webSocketDebuggerUrl);
    await new Promise((yes,no) => {socket.onopen=yes;socket.onerror=no});
    const pending = new Map();
    let id = 0;
    socket.onmessage = ({data}) => {
      const message = JSON.parse(data);
      const request = pending.get(message.id);
      if (request) {
        pending.delete(message.id);
        if (message.error) request.reject(message.error);
        else request.done(message.result);
      }
    };
    const send = (method, params = {}) => new Promise((done,reject) => {
      pending.set(++id, {done,reject});
      socket.send(JSON.stringify({id,method,params}));
    });
    const run = async expression => {
      const reply = await send("Runtime.evaluate",{expression,returnByValue:true,awaitPromise:true});
      assert.ok(!reply.exceptionDetails, JSON.stringify(reply.exceptionDetails));
      return reply.result.value;
    };
    const url = pathToFileURL(resolve(__dirname, "index.html")).href;
    async function load(width,height,mobile,preference) {
      await send("Emulation.setDeviceMetricsOverride",{width,height,mobile,deviceScaleFactor:1});
      await send("Emulation.setEmulatedMedia",{features:[{name:"prefers-reduced-motion",value:preference}]});
      await send("Page.navigate",{url});
      await delay(1000);
      await run("document.fonts.ready.then(() => true)");
    }
    async function screenshot(name, full = false) {
      const options = {format:"png",captureBeyondViewport:full};
      if (full) {
        const {cssContentSize: size} = await send("Page.getLayoutMetrics");
        options.clip = {x:0,y:0,width:size.width,height:size.height,scale:1};
      }
      const {data} = await send("Page.captureScreenshot",options);
      await fs.writeFile(resolve(__dirname, "..", "screenshots", name+".png"),Buffer.from(data,"base64"));
    }
    await load(1440,900,false,"no-preference");
    assert.equal(await run('document.querySelectorAll("main > section").length'),3);
    assert.ok(await run('document.fonts.check("48px Newsreader") && document.querySelector(".hero-image").naturalWidth > 0'));
    await screenshot("abrid-desktop");
    await run('document.querySelector(".motion-toggle").focus()');
    await send("Input.dispatchKeyEvent",{type:"keyDown",key:"Tab",code:"Tab",windowsVirtualKeyCode:9});
    await send("Input.dispatchKeyEvent",{type:"keyUp",key:"Tab",code:"Tab",windowsVirtualKeyCode:9});
    assert.equal(await run('document.activeElement.tagName'),"SUMMARY");
    assert.ok(await run('document.querySelector("summary").matches(":focus-visible")'));
    await send("Input.dispatchKeyEvent",{type:"keyDown",key:" ",code:"Space",text:" ",windowsVirtualKeyCode:32});
    await send("Input.dispatchKeyEvent",{type:"keyUp",key:" ",code:"Space",windowsVirtualKeyCode:32});
    await delay(100);
    assert.ok(await run('document.querySelector("details").open'));
    await run('document.querySelector("summary").click()');
    assert.equal(await run('document.querySelector("details").open'),false);
    await run('document.querySelector(".motion-toggle").click()');
    assert.equal(await run('getComputedStyle(document.querySelector(".hero-glow")).animationPlayState'),"paused");
    await run('document.querySelector(".motion-toggle").click(); document.activeElement.blur()');
    await run('document.querySelector("#memories").scrollIntoView()');
    await delay(950);
    assert.equal(await run('document.querySelectorAll(".memory.revealed").length'),3);
    assert.ok(await run('Array.from(document.querySelectorAll(".photo img")).every(img => img.alt && img.naturalWidth > 0)'));
    await run("scrollTo(0,0)");
    await screenshot("abrid-full",true);
    await load(390,844,true,"reduce");
    assert.equal(await run("document.documentElement.scrollWidth"),390);
    assert.equal(await run('getComputedStyle(document.querySelector(".hero-glow")).animationName'),"none");
    assert.equal(await run('getComputedStyle(document.querySelector(".motion-toggle")).display'),"none");
    assert.equal(await run('document.querySelectorAll(".memory.waiting").length'),0);
    await screenshot("abrid-mobile");
    await run('document.querySelector("summary").click()');
    assert.ok(await run('document.querySelector("details").open && getComputedStyle(document.querySelector(".envelope-flap")).transitionDuration === "0s"'));
    await run('document.querySelector("summary").scrollIntoView({block:"center"})');
    await screenshot("abrid-open-mobile");
    console.log("Passed desktop and mobile Edge checks for layout, keyboard disclosure, motion pause, photo reveal, local assets, and reduced motion.");
  } finally {
    socket?.close();
    edge.kill();
    edge.unref();
  }
}

verify().catch(error => {console.error(error);process.exitCode=1});
