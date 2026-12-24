// Compiles a dart2wasm-generated main module from `source` which can then
// be instantiated via the `instantiate` method.
//
// `source` needs to be a `Response` object (or promise thereof) e.g. created
// via the `fetch()` JS API.
export async function compileStreaming(source) {
  const builtins = {builtins: ['js-string'], importedStringConstants: ''};
  return new CompiledApp(
      await _compileStreaming(source, builtins), builtins);
}

// Compiles a dart2wasm-generated wasm module from `bytes` which is then
// instantiable via the `instantiate` method.
export async function compile(bytes) {
  const builtins = {builtins: ['js-string'], importedStringConstants: ''};
  return new CompiledApp(await WebAssembly.compile(bytes, builtins), builtins);
}

let _isCompileStreamingSupported;
async function _compileStreaming(source, builtins) {
  _isCompileStreamingSupported ??= WebAssembly.compileStreaming(
    new Response(
      new Uint8Array([0,97,115,109,1,0,0,0,1,4,1,96,0,0,2,23,1,14,119,97,115,109,58,106,115,45,115,116,114,105,110,103,4,99,97,115,116,0,0]),
      {headers: {'Content-Type': 'application/wasm'}},
    ),
    builtins,
  ).then(() => false, (e) => e instanceof WebAssembly.CompileError);
  if (await _isCompileStreamingSupported) {
    return WebAssembly.compileStreaming(source, builtins);
  }
  return WebAssembly.compile(await (await source).arrayBuffer(), builtins);
}

class CompiledApp {
  constructor(module, builtins) {
    this.module = module;
    this.builtins = builtins;
  }

  // The second argument is an options object containing:
  // `loadDeferredModules` is a JS function that takes an array of module names
  //   matching wasm files produced by the dart2wasm compiler. It also takes a
  //   callback that should be invoked for each loaded module with 2 arguments:
  //   (1) the module name, (2) the loaded module in a format supported by
  //   `WebAssembly.compile` or `WebAssembly.compileStreaming`. The callback
  //   returns a Promise that resolves when the module is instantiated.
  //   loadDeferredModules should return a Promise that resolves when all the
  //   modules have been loaded and the callback promises have resolved.
  // `loadDeferredId` is a JS function that takes load ID produced by the
  //   compiler when the `use-load-ids` option is passed. Each load ID maps to
  //   one or more wasm files as specified in the emitted JSON file. It also
  //   takes a callback that should be invoked for each loaded module with 2
  //   arguments: (1) the module name, (2) the loaded module in a format
  //   supported by `WebAssembly.compile` or `WebAssembly.compileStreaming`.
  //   The callback returns a Promise that resolves when the module is
  //   instantiated.
  //   loadDeferredId should return a Promise that resolves when all the
  //   modules have been loaded and the callback promises have resolved.
  async instantiate(additionalImports, {loadDeferredModules, loadDeferredId} = {}) {
    let dartInstance;

    // Prints to the console
    function printToConsole(value) {
      if (typeof dartPrint == "function") {
        dartPrint(value);
        return;
      }
      if (typeof console == "object" && typeof console.log != "undefined") {
        console.log(value);
        return;
      }
      if (typeof print == "function") {
        print(value);
        return;
      }

      throw "Unable to print message: " + value;
    }

    // A special symbol attached to functions that wrap Dart functions.
    const jsWrappedDartFunctionSymbol = Symbol("JSWrappedDartFunction");

    function finalizeWrapper(dartFunction, wrapped) {
      wrapped.dartFunction = dartFunction;
      wrapped[jsWrappedDartFunctionSymbol] = true;
      return wrapped;
    }

    // Imports
    const dart2wasm = {
            AB: (l, r) => l === r,
      AC: o => o.byteOffset,
      AD: x0 => x0.clearMarks,
      B: s => printToConsole(s),
      BB: (jsArray, jsArrayOffset, wasmArray, wasmArrayOffset, length) => {
        const setValue = dartInstance.exports.$wasmF32ArraySet;
        for (let i = 0; i < length; i++) {
          setValue(wasmArray, wasmArrayOffset + i, jsArray[jsArrayOffset + i]);
        }
      },
      BC: Function.prototype.call.bind(DataView.prototype.setInt8),
      BD: x0 => x0.clearMeasures,
      C: Function.prototype.call.bind(Number.prototype.toString),
      CB: (jsArray, jsArrayOffset, wasmArray, wasmArrayOffset, length) => {
        const setValue = dartInstance.exports.$wasmF64ArraySet;
        for (let i = 0; i < length; i++) {
          setValue(wasmArray, wasmArrayOffset + i, jsArray[jsArrayOffset + i]);
        }
      },
      CC: (o, offsetInBytes, lengthInBytes) => {
        var dst = new ArrayBuffer(lengthInBytes);
        new Uint8Array(dst).set(new Uint8Array(o, offsetInBytes, lengthInBytes));
        return new DataView(dst);
      },
      CD: x0 => x0.mark,
      D: Function.prototype.call.bind(BigInt.prototype.toString),
      DB: (jsArray, jsArrayOffset, wasmArray, wasmArrayOffset, length) => {
        const setValue = dartInstance.exports.$wasmI8ArraySet;
        for (let i = 0; i < length; i++) {
          setValue(wasmArray, wasmArrayOffset + i, jsArray[jsArrayOffset + i]);
        }
      },
      DC: (o, start, length) => new Int8Array(o.buffer, o.byteOffset + start, length),
      DD: x0 => x0.measure,
      E: (exn) => {
        let stackString = exn.toString();
        let frames = stackString.split('\n');
        let drop = 4;
        if (frames[0].startsWith('Error')) {
            drop += 1;
        }
        return frames.slice(drop).join('\n');
      },
      EB: (jsArray, jsArrayOffset, wasmArray, wasmArrayOffset, length) => {
        const setValue = dartInstance.exports.$wasmI16ArraySet;
        for (let i = 0; i < length; i++) {
          setValue(wasmArray, wasmArrayOffset + i, jsArray[jsArrayOffset + i]);
        }
      },
      EC: Function.prototype.call.bind(DataView.prototype.getInt8),
      ED: () => globalThis.performance,
      F: () => new Error().stack,
      FB: (jsArray, jsArrayOffset, wasmArray, wasmArrayOffset, length) => {
        const setValue = dartInstance.exports.$wasmI32ArraySet;
        for (let i = 0; i < length; i++) {
          setValue(wasmArray, wasmArrayOffset + i, jsArray[jsArrayOffset + i]);
        }
      },
      FC: Function.prototype.call.bind(DataView.prototype.setUint8),
      FD: (handle) => clearInterval(handle),
      G: s => JSON.stringify(s),
      GB: (x0,x1) => x0[x1],
      GC: (o, start, length) => new Uint8ClampedArray(o.buffer, o.byteOffset + start, length),
      GD: (ms, c) =>
      setInterval(() => dartInstance.exports.$invokeCallback(c), ms),
      H: Function.prototype.call.bind(Number.prototype.toString),
      HB: (o, p, r) => o.replace(p, () => r),
      HC: Function.prototype.call.bind(DataView.prototype.setUint16),
      HD: () => Date.now(),
      I: Function.prototype.call.bind(String.prototype.indexOf),
      IB: (handle) => clearTimeout(handle),
      IC: (o, start, length) => new Uint16Array(o.buffer, o.byteOffset + start, length),
      ID: s => {
        if (/[[\]{}()*+?.\\^$|]/.test(s)) {
            s = s.replace(/[[\]{}()*+?.\\^$|]/g, '\\$&');
        }
        return s;
      },
      J: (s, p, i) => s.lastIndexOf(p, i),
      JB: (ms, c) =>
      setTimeout(() => dartInstance.exports.$invokeCallback(c),ms),
      JC: Function.prototype.call.bind(DataView.prototype.getUint16),
      JD: (o, p) => p in o,
      K: o => o,
      KB: x0 => x0.length,
      KC: o => o.byteLength,
      KD: o => typeof o === 'function' && o[jsWrappedDartFunctionSymbol] === true,
      L: o => {
        if (o === undefined || o === null) return 0;
        if (typeof o === 'number') return 1;
        return 2;
      },
      LB: x0 => x0.input,
      LC: Function.prototype.call.bind(DataView.prototype.setInt16),
      LD: f => f.dartFunction,
      M: x0 => x0.index,
      MB: (d, precision) => d.toPrecision(precision),
      MC: (o, start, length) => new Int16Array(o.buffer, o.byteOffset + start, length),
      MD: (wasmFunction,f) => finalizeWrapper(f, function(x0) { return wasmFunction(f,arguments.length,x0) }),
      N: o => String(o),
      NB: d => d.toExponential(),
      NC: Function.prototype.call.bind(DataView.prototype.getInt16),
      ND: (wasmFunction,f) => finalizeWrapper(f, function(x0,x1) { return wasmFunction(f,arguments.length,x0,x1) }),
      O: o => o === undefined,
      OB: (d, f) => d.toExponential(f),
      OC: Function.prototype.call.bind(DataView.prototype.setUint32),
      OD: (p, s, f) => p.then(s, (e) => f(e, e === undefined)),
      P: (x0,x1) => x0.exec(x1),
      PB: (d, digits) => d.toFixed(digits),
      PC: (o, start, length) => new Uint32Array(o.buffer, o.byteOffset + start, length),
      PD: (o) => new DataView(o.buffer, o.byteOffset, o.byteLength),
      Q: (x0,x1) => { x0.lastIndex = x1 },
      QB: s => s.trimRight(),
      QC: Function.prototype.call.bind(DataView.prototype.getUint32),
      QD: (o, i) => o[i],
      R: o => o,
      RB: s => s.trimLeft(),
      RC: Function.prototype.call.bind(DataView.prototype.setInt32),
      RD: o => o.length,
      S: (s, m) => {
        try {
          return new RegExp(s, m);
        } catch (e) {
          return String(e);
        }
      },
      SB: s => s.trim(),
      SC: (o, start, length) => new Int32Array(o.buffer, o.byteOffset + start, length),
      SD: o => {
        if (o === undefined) return 1;
        var type = typeof o;
        if (type === 'boolean') return 2;
        if (type === 'number') return 3;
        if (type === 'string') return 4;
        if (o instanceof Array) return 5;
        if (ArrayBuffer.isView(o)) {
          if (o instanceof Int8Array) return 6;
          if (o instanceof Uint8Array) return 7;
          if (o instanceof Uint8ClampedArray) return 8;
          if (o instanceof Int16Array) return 9;
          if (o instanceof Uint16Array) return 10;
          if (o instanceof Int32Array) return 11;
          if (o instanceof Uint32Array) return 12;
          if (o instanceof Float32Array) return 13;
          if (o instanceof Float64Array) return 14;
          if (o instanceof DataView) return 15;
        }
        if (o instanceof ArrayBuffer) return 16;
        // Feature check for `SharedArrayBuffer` before doing a type-check.
        if (globalThis.SharedArrayBuffer !== undefined &&
            o instanceof SharedArrayBuffer) {
            return 17;
        }
        if (o instanceof Promise) return 18;
        return 19;
      },
      T: o => o instanceof RegExp,
      TB: s => s.toUpperCase(),
      TC: Function.prototype.call.bind(DataView.prototype.getInt32),
      TD: x0 => x0.groups,
      U: (string, times) => string.repeat(times),
      UB: Object.is,
      UC: Function.prototype.call.bind(DataView.prototype.setBigUint64),
      UD: x0 => globalThis.Object.keys(x0),
      V: o => o,
      VB: Function.prototype.call.bind(String.prototype.toLowerCase),
      VC: (o, start, length) => new BigUint64Array(o.buffer, o.byteOffset + start, length),
      VD: () => {
        // On browsers return `globalThis.location.href`
        if (globalThis.location != null) {
          return globalThis.location.href;
        }
        return null;
      },
      W: o => {
        if (o === undefined || o === null) return 0;
        if (typeof o === 'boolean') return 1;
        return 2;
      },
      WB: (string, token) => string.split(token),
      WC: Function.prototype.call.bind(DataView.prototype.getBigUint64),
      X: x0 => x0.dotAll,
      XB: o => o instanceof Array,
      XC: Function.prototype.call.bind(DataView.prototype.setBigInt64),
      Y: x0 => x0.unicode,
      YB: (a, i) => a[i],
      YC: (o, start, length) => new BigInt64Array(o.buffer, o.byteOffset + start, length),
      Z: x0 => x0.ignoreCase,
      ZB: (a, b) => a == b ? 0 : (a > b ? 1 : -1),
      ZC: Function.prototype.call.bind(DataView.prototype.getBigInt64),
      a: x0 => x0.multiline,
      aB: (a, i, v) => a[i] = v,
      aC: Function.prototype.call.bind(DataView.prototype.getFloat32),
      b: (exn) => {
        if (exn instanceof Error) {
          return exn.stack;
        } else {
          return null;
        }
      },
      bB: (a, l) => a.length = l,
      bC: Function.prototype.call.bind(DataView.prototype.setFloat32),
      c: (wasmFunction,f) => finalizeWrapper(f, function(x0,x1) { return wasmFunction(f,arguments.length,x0,x1) }),
      cB: (a, i) => a.splice(i, 1),
      cC: (t, s) => t.set(s),
      d: x0 => { globalThis.koalaDart = x0 },
      dB: (a, i) => a.splice(i, 1)[0],
      dC: (o, start, length) => new Float32Array(o.buffer, o.byteOffset + start, length),
      e: (wasmFunction,f) => finalizeWrapper(f, function(x0,x1) { return wasmFunction(f,arguments.length,x0,x1) }),
      eB: a => a.pop(),
      eC: Function.prototype.call.bind(DataView.prototype.setFloat64),
      f: x0 => new Promise(x0),
      fB: (a, t) => a.concat(t),
      fC: Function.prototype.call.bind(DataView.prototype.getFloat64),
      g: (x0,x1,x2) => x0.call(x1,x2),
      gB: (a, s, e) => a.slice(s, e),
      gC: (o, start, length) => new Float64Array(o.buffer, o.byteOffset + start, length),
      h: (o, p, v) => o[p] = v,
      hB: (a, i, v) => a.splice(i, 0, v),
      hC: (b, o) => new DataView(b, o),
      i: (o,s,v) => o[s] = v,
      iB: (a, s, e) => a.splice(s, e),
      iC: (b, o, l) => new DataView(b, o, l),
      j: () => Symbol("jsBoxedDartObjectProperty"),
      jB: (a, i) => a.push(i),
      jC: l => new DataView(new ArrayBuffer(l)),
      k: () => ({}),
      kB: (a, l) => a.length = l,
      kC: x0 => x0.pop(),
      l: (constructor, args) => {
        const factoryFunction = constructor.bind.apply(
            constructor, [null, ...args]);
        return new factoryFunction();
      },
      lB: (a, s) => a.join(s),
      lC: x0 => x0.flags,
      m: x0 => new Array(x0),
      mB: a => a.length,
      mC: () => {
        return typeof process != "undefined" &&
               Object.prototype.toString.call(process) == "[object process]" &&
               process.platform == "win32"
      },
      n: o => [o],
      nB: (o, p, r) => o.replaceAll(p, () => r),
      nC: () => typeof dartUseDateNowForTicks !== "undefined",
      o: (o0, o1) => [o0, o1],
      oB: (x0,x1) => x0.test(x1),
      oC: () => Date.now(),
      p: (o0, o1, o2) => [o0, o1, o2],
      pB: (decoder, codeUnits) => decoder.decode(codeUnits),
      pC: () => 1000 * performance.now(),
      q: (o0, o1, o2, o3) => [o0, o1, o2, o3],
      qB: (o, start, length) => new Uint8Array(o.buffer, o.byteOffset + start, length),
      qC: s => new Date(s * 1000).getTimezoneOffset() * 60,
      r: (x0,x1,x2) => { x0[x1] = x2 },
      rB: () => new TextDecoder("utf-8", {fatal: true}),
      rC: Date.now,
      s: (o, p) => o[p],
      sB: () => new TextDecoder("utf-8", {fatal: false}),
      sC: secondsSinceEpoch => {
        const date = new Date(secondsSinceEpoch * 1000);
        const match = /\((.*)\)/.exec(date.toString());
        if (match == null) {
            // This should never happen on any recent browser.
            return '';
        }
        return match[1];
      },
      t: () => globalThis,
      tB: (s) => +s,
      tC: x0 => x0.clearMarks(),
      u: (c) =>
      queueMicrotask(() => dartInstance.exports.$invokeCallback(c)),
      uB: s => {
        if (!/^\s*[+-]?(?:Infinity|NaN|(?:\.\d+|\d+(?:\.\d*)?)(?:[eE][+-]?\d+)?)\s*$/.test(s)) {
          return NaN;
        }
        return parseFloat(s);
      },
      uC: x0 => x0.clearMeasures(),
      v: (map, o, v) => map.set(o, v),
      vB: (x0,x1) => x0.getRandomValues(x1),
      vC: (x0,x1) => x0.parse(x1),
      w: () => new WeakMap(),
      wB: Function.prototype.call.bind(DataView.prototype.getUint8),
      wC: (x0,x1,x2) => x0.mark(x1,x2),
      x: (map, o) => map.get(o),
      xB: () => globalThis.crypto,
      xC: (x0,x1,x2,x3) => x0.measure(x1,x2,x3),
      y: x0 => x0.random(),
      yB: Function.prototype.call.bind(Object.getOwnPropertyDescriptor(DataView.prototype, 'byteLength').get),
      yC: (o) => {
        const typeofValue = typeof o;
        return (typeofValue === 'object') ||
            typeofValue === 'function';
      },
      z: () => globalThis.Math,
      zB: o => o.buffer,
      zC: () => globalThis.JSON,

    };

    const baseImports = {
      _: dart2wasm,
      Math: Math,
      Date: Date,
      Object: Object,
      Array: Array,
      Reflect: Reflect,
      WebAssembly: {
        JSTag: WebAssembly.JSTag,
      },
      "": new Proxy({}, { get(_, prop) { return prop; } }),

    };

    

    dartInstance = await WebAssembly.instantiate(this.module, {
      ...baseImports,
      ...additionalImports,
      
    });

    return new InstantiatedApp(this, dartInstance);
  }
}

class InstantiatedApp {
  constructor(compiledApp, instantiatedModule) {
    this.compiledApp = compiledApp;
    this.instantiatedModule = instantiatedModule;
  }

  // Call the main function with the given arguments.
  invokeMain(...args) {
    this.instantiatedModule.exports.$invokeMain(args);
  }
}
