import 'dart:collection';

import 'package:dart_eval/dart_eval_bridge.dart';
import 'package:dart_eval/stdlib/core.dart';

import 'typed_instance.dart';
import 'typed_interop.dart';

/// Creates collection backing stores with Dart guest equality semantics.
abstract final class TypedCollections {
  static final _nativeWrappers = Expando<Expando<$Value>>();

  static bool _canRemember(Object? value) =>
      value != null &&
      value is! num &&
      value is! bool &&
      value is! String &&
      value is! Record;

  /// Preserve the original type witness when a native collection receives an
  /// exported wrapper. Both runtimes and native values are weak identity keys.
  static Object? exportNativeValue(Runtime? runtime, $Value wrapper) {
    final value = wrapper.$value;
    if (runtime != null && _canRemember(value)) {
      (_nativeWrappers[runtime] ??= Expando<$Value>())[value!] = wrapper;
    }
    return value;
  }

  /// Host collection callbacks receive unboxed keys. Restore guest receivers
  /// before invoking their operators, including native bridge subclasses.
  static $Value? boxNativeKey(Runtime runtime, Object? value) {
    if (value == null || value is $null) return null;
    if (value is $Bridge) {
      final guest = TypedInterop.bridgeGuest(value);
      if (guest != null) return guest.dispatchRoot;
    }
    if (_canRemember(value)) {
      final wrapper = _nativeWrappers[runtime]?[value];
      if (wrapper != null) return wrapper;
    }
    if (value is List || value is Map || value is Set || value is Function) {
      return TypedInterop.boxExternal(value, runtime: runtime);
    }
    // Opaque native Object keys need their ordinary host operators even when
    // no type autowrapper has been registered for them.
    return runtime.wrapAlways(value);
  }

  static bool nativeKeyEquals(Runtime runtime, Object? left, Object? right) =>
      TypedInterop.equals(
        runtime,
        boxNativeKey(runtime, left),
        boxNativeKey(runtime, right),
      );

  static int nativeKeyHash(Runtime runtime, Object? value) {
    final key = boxNativeKey(runtime, value);
    if (key == null) return null.hashCode;
    return TypedInterop.toInt(
      TypedInterop.getProperty(runtime, key, 'hashCode'),
    );
  }

  // Koala.app: mesma causa do conjunto abaixo; o mapa também vira tabela de baldes.
  static Map<Object?, Object?> newMap(Runtime? runtime) => _Mapa(runtime, false);

  // Koala.app: no dart2wasm, LinkedHashSet/LinkedHashMap com igualdade própria caem em `unreachable` ao chamar
  // o hashCode (despacho dinâmico do fecho). O conjunto vira uma tabela de baldes por hash, com a mesma igualdade
  // e a mesma ordem de inserção.
  static Set<Object?> newSet(Runtime? runtime) => _Conjunto(runtime, false);

  /// Backing stores for `const` collections. Const keys are evaluated
  /// objects: the VM refuses const keys that override `hashCode`, so lookups
  /// hash by identity and never dispatch to guest `hashCode`/`==`.
  static Map<Object?, Object?> newConstMap(Runtime? runtime) => _Mapa(runtime, true);

  /// [newConstMap] for sets.
  static Set<Object?> newConstSet(Runtime? runtime) => _Conjunto(runtime, true);

  /// Copies [m]'s entries into a canonical-key map ([newConstMap]).
  static Map<Object?, Object?> canonicalizeMap(
    Map<dynamic, dynamic> m,
    Runtime? runtime,
  ) => newConstMap(runtime)..addAll(m);

  /// [canonicalizeMap] for sets.
  static Set<Object?> canonicalizeSet(Set<dynamic> s, Runtime? runtime) =>
      newConstSet(runtime)..addAll(s);

  static bool _constKeyEquals(Runtime? runtime, Object? left, Object? right) {
    if (left is $null) left = null;
    if (right is $null) right = null;
    if (identical(left, right)) return true;
    if (left is TypedInstance ||
        right is TypedInstance ||
        left is EvalFunction ||
        right is EvalFunction) {
      return false;
    }
    if (left is $Value && right is $Value) {
      return (left.runtimeType == $Object && right.runtimeType == $Object) ||
          TypedInterop.equals(runtime, left, right);
    }
    return left == right;
  }

  static int _constKeyHash(Object? k) => switch (k) {
    null || $null() => null.hashCode,
    TypedInstance() || EvalFunction() => identityHashCode(k),
    $int p => p.$value.hashCode,
    $double p => p.$value.hashCode,
    $bool p => p.$value.hashCode,
    $String p => p.$value.hashCode,
    _ => k.hashCode,
  };

  // Koala.app: igualdade do Dart (usa o == da classe da pessoa) para List.contains, indexOf e remove.
  static Object? _semCaixa(Object? x) => switch (x) {
    $null() => null,
    $int p => p.$value,
    $double p => p.$value,
    $bool p => p.$value,
    $String p => p.$value,
    _ => x,
  };
  static bool iguais(Runtime? runtime, Object? a, Object? b) {
    final ua = _semCaixa(a), ub = _semCaixa(b);
    if (ua == null || ub == null || ua is num || ua is bool || ua is String) return ua == ub;
    return _equals(runtime, a, b);
  }
  static int indiceDe(Runtime? runtime, List l, Object? e, int inicio) {
    for (var i = inicio < 0 ? 0 : inicio; i < l.length; i++) {
      if (iguais(runtime, l[i], e)) return i;
    }
    return -1;
  }
  static int ultimoIndiceDe(Runtime? runtime, List l, Object? e, int? inicio) {
    var i = inicio ?? l.length - 1;
    if (i >= l.length) i = l.length - 1;
    for (; i >= 0; i--) {
      if (iguais(runtime, l[i], e)) return i;
    }
    return -1;
  }

  static bool _equals(Runtime? runtime, Object? left, Object? right) {
    // `null` may arrive either as the host null or boxed as `$null`
    // depending on the value representation that produced it.
    if (left is $null) left = null;
    if (right is $null) right = null;
    if (identical(left, right)) return true;
    if (left == null || right == null) return false;
    if (_isScalar(left) && _isScalar(right)) {
      return (left as $Value).$value == (right as $Value).$value;
    }
    if (left is TypedInstance) {
      return TypedInterop.toBool(
        left.invoke('==', 1, right, null, runtime: left.runtime ?? runtime),
      );
    }
    if (left.runtimeType == $Object) {
      return (left as $Object).$value ==
          TypedInterop.exportExternal(right, runtime: runtime);
    }
    return left == right;
  }

  static int _hash(Runtime? runtime, Object? value) {
    if (value == null) return null.hashCode;
    if (_isScalar(value)) return (value as $Value).$value.hashCode;
    if (value is TypedInstance) {
      return TypedInterop.toInt(
        value.getProperty('hashCode', runtime: value.runtime ?? runtime),
      );
    }
    if (value.runtimeType == $Object) return (value as $Object).$value.hashCode;
    return value.hashCode;
  }

  static bool _isScalar(Object value) =>
      value is $int ||
      value is $double ||
      value is $bool ||
      value is $String ||
      value is $null;
}


class _Conjunto extends SetBase<Object?> {
  _Conjunto(this._runtime, this._const);
  final Runtime? _runtime;
  final bool _const;
  final Map<int, List<Object?>> _baldes = {};
  final List<Object?> _ordem = [];
  int _hashDe(Object? v) => _const ? TypedCollections._constKeyHash(v) : TypedCollections._hash(_runtime, v);
  bool _igual(Object? a, Object? b) => _const ? TypedCollections._constKeyEquals(_runtime, a, b) : TypedCollections._equals(_runtime, a, b);
  Object? _achar(Object? v) {
    final b = _baldes[_hashDe(v)];
    if (b == null) return _nada;
    for (final x in b) {
      if (_igual(x, v)) return x;
    }
    return _nada;
  }
  static const _nada = _Ausente();
  @override
  bool add(Object? value) {
    if (!identical(_achar(value), _nada)) return false;
    (_baldes[_hashDe(value)] ??= []).add(value);
    _ordem.add(value);
    return true;
  }
  @override
  bool contains(Object? element) => !identical(_achar(element), _nada);
  @override
  Iterator<Object?> get iterator => List<Object?>.of(_ordem).iterator;
  @override
  int get length => _ordem.length;
  @override
  Object? lookup(Object? element) { final x = _achar(element); return identical(x, _nada) ? null : x; }
  @override
  bool remove(Object? value) {
    final x = _achar(value);
    if (identical(x, _nada)) return false;
    _baldes[_hashDe(value)]!.removeWhere((y) => identical(y, x));
    _ordem.removeWhere((y) => identical(y, x));
    return true;
  }
  @override
  Set<Object?> toSet() => _Conjunto(_runtime, _const)..addAll(_ordem);
}

class _Ausente {
  const _Ausente();
}

class _Mapa extends MapBase<Object?, Object?> {
  _Mapa(this._runtime, this._const);
  final Runtime? _runtime;
  final bool _const;
  final Map<int, List<int>> _baldes = {};
  final List<Object?> _chaves = [];
  final List<Object?> _valores = [];
  final List<bool> _vivo = [];
  int _total = 0;
  int _hashDe(Object? v) => _const ? TypedCollections._constKeyHash(v) : TypedCollections._hash(_runtime, v);
  bool _igual(Object? a, Object? b) => _const ? TypedCollections._constKeyEquals(_runtime, a, b) : TypedCollections._equals(_runtime, a, b);
  int _indice(Object? k) {
    final b = _baldes[_hashDe(k)];
    if (b == null) return -1;
    for (final i in b) {
      if (_igual(_chaves[i], k)) return i;
    }
    return -1;
  }
  @override
  Object? operator [](Object? key) { final i = _indice(key); return i < 0 ? null : _valores[i]; }
  @override
  void operator []=(Object? key, Object? value) {
    final i = _indice(key);
    if (i >= 0) { _valores[i] = value; return; }
    (_baldes[_hashDe(key)] ??= []).add(_chaves.length);
    _chaves.add(key); _valores.add(value); _vivo.add(true); _total++;
  }
  @override
  bool containsKey(Object? key) => _indice(key) >= 0;
  @override
  void clear() { _baldes.clear(); _chaves.clear(); _valores.clear(); _vivo.clear(); _total = 0; }
  @override
  Iterable<Object?> get keys => [for (var i = 0; i < _chaves.length; i++) if (_vivo[i]) _chaves[i]];
  @override
  int get length => _total;
  @override
  Object? remove(Object? key) {
    final i = _indice(key);
    if (i < 0) return null;
    final v = _valores[i];
    _baldes[_hashDe(key)]!.remove(i);
    _vivo[i] = false; _chaves[i] = null; _valores[i] = null; _total--;
    return v;
  }
}
