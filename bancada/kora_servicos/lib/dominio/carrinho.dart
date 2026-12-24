// Carrinho imutável com dinheiro em centavos (tarefa 2 do projeto final).
import '../dados/modelos.dart';

class Carrinho {
  final List<ItemCarrinho> itens;
  const Carrinho([this.itens = const []]);

  static const maximoPorProduto = 20;
  static const freteCentavos = 590;
  static const freteGratisAPartirDe = 5000;

  int quantidadeDe(String id) {
    for (final i in itens) {
      if (i.produto.id == id) return i.quantidade;
    }
    return 0;
  }

  int get quantidadeTotal => itens.fold(0, (s, i) => s + i.quantidade);

  Carrinho adicionar(Produto p, [int quantidade = 1]) {
    final atual = quantidadeDe(p.id);
    final nova = (atual + quantidade).clamp(0, maximoPorProduto);
    if (atual == 0) return Carrinho([...itens, ItemCarrinho(p, nova)]);
    return Carrinho([
      for (final i in itens)
        i.produto.id == p.id ? ItemCarrinho(i.produto, nova) : i,
    ]);
  }

  Carrinho remover(String id, [int quantidade = 1]) {
    return Carrinho([
      for (final i in itens)
        if (i.produto.id != id)
          i
        else if (i.quantidade > quantidade)
          ItemCarrinho(i.produto, i.quantidade - quantidade),
    ]);
  }

  int get subtotal =>
      itens.fold(0, (s, i) => s + i.produto.precoCentavos * i.quantidade);

  /// Desconto em %, arredondado para o centavo mais próximo (metade sobe), só com inteiros.
  int desconto(int porcento) => (subtotal * porcento + 50) ~/ 100;

  int freteSobre(int valor) =>
      itens.isEmpty || valor >= freteGratisAPartirDe ? 0 : freteCentavos;

  int total({int cupom = 0}) {
    final comDesconto = subtotal - desconto(cupom);
    return comDesconto + freteSobre(comDesconto);
  }
}
