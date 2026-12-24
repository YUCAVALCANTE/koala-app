extension Reais on int {
  /// 123456 -> "R$ 1.234,56" (centavos inteiros, sem double no caminho).
  String get emReais {
    final negativo = this < 0;
    final c = abs();
    final inteiro = (c ~/ 100).toString();
    final grupos = <String>[];
    for (var fim = inteiro.length; fim > 0; fim -= 3) {
      grupos.insert(0, inteiro.substring(fim - 3 < 0 ? 0 : fim - 3, fim));
    }
    final centavos = (c % 100).toString().padLeft(2, '0');
    return '${negativo ? '-' : ''}R\$ ${grupos.join('.')},$centavos';
  }
}
