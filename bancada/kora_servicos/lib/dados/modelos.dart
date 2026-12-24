// Modelos imutáveis. Recusam JSON ruim na fronteira, com FormatException (tarefa 1 do projeto final).

class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({
    required this.id,
    required this.nome,
    required this.precoCentavos,
  });

  factory Produto.fromJson(Map<String, Object?> j) {
    return switch (j) {
      {
        'id': final String id,
        'nome': final String nome,
        'precoCentavos': final int preco,
      }
          when id.isNotEmpty && nome.trim().isNotEmpty && preco >= 0 =>
        Produto(id: id, nome: nome.trim(), precoCentavos: preco),
      _ => throw FormatException('Produto inválido: $j'),
    };
  }

  Map<String, Object?> toJson() => {
    'id': id,
    'nome': nome,
    'precoCentavos': precoCentavos,
  };

  Produto copyWith({String? nome, int? precoCentavos}) => Produto(
    id: id,
    nome: nome ?? this.nome,
    precoCentavos: precoCentavos ?? this.precoCentavos,
  );

  @override
  bool operator ==(Object other) =>
      other is Produto &&
      other.id == id &&
      other.nome == nome &&
      other.precoCentavos == precoCentavos;

  @override
  int get hashCode => Object.hash(id, nome, precoCentavos);

  @override
  String toString() => 'Produto($id, $nome, $precoCentavos)';
}

class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);

  factory Horario.fromJson(Map<String, Object?> j) {
    if (j case {'linha': final String linha, 'saida': final String texto}
        when linha.isNotEmpty) {
      final saida = DateTime.tryParse(texto);
      if (saida != null) return Horario(linha, saida);
    }
    throw FormatException('Horário inválido: $j');
  }

  @override
  bool operator ==(Object other) =>
      other is Horario && other.linha == linha && other.saida == saida;

  @override
  int get hashCode => Object.hash(linha, saida);
}

class ItemCarrinho {
  final Produto produto;
  final int quantidade;
  const ItemCarrinho(this.produto, this.quantidade);
}

class Pedido {
  final String id;
  final int totalCentavos;
  const Pedido(this.id, this.totalCentavos);
}
