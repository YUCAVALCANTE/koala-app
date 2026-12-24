import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/dados/modelos.dart';
import 'package:kora_servicos/dominio/carrinho.dart';
import 'package:kora_servicos/dominio/dinheiro.dart';

const pao = Produto(id: 'pao', nome: 'Pão francês (6)', precoCentavos: 750);
const bolo = Produto(id: 'bolo', nome: 'Bolo de fubá', precoCentavos: 1290);

void main() {
  test('soma quantidade, respeita o limite e não muda o original', () {
    const vazio = Carrinho();
    final c = vazio.adicionar(pao).adicionar(pao, 2);
    expect(
      [c.itens.length, c.quantidadeDe('pao'), vazio.itens.length],
      [1, 3, 0],
    );
    expect(
      const Carrinho()
          .adicionar(pao, 15)
          .adicionar(pao, 10)
          .quantidadeDe('pao'),
      20,
    );
  });

  test('remover até zero tira o item', () {
    expect(
      const Carrinho().adicionar(bolo, 2).remover('bolo', 2).itens,
      isEmpty,
    );
  });

  test('desconto arredonda metade para cima, só com inteiros', () {
    const bala = Produto(id: 'bala', nome: 'Bala', precoCentavos: 5);
    expect(
      const Carrinho()
          .adicionar(pao, 3)
          .adicionar(bolo)
          .adicionar(bala)
          .desconto(10),
      355,
    );
  });

  test('frete depois do desconto; vazio não paga', () {
    const cesta = Produto(id: 'cesta', nome: 'Cesta', precoCentavos: 5500);
    expect(const Carrinho().adicionar(cesta).total(cupom: 10), 5540);
    expect(const Carrinho().total(), 0);
  });

  test('reais formatados', () {
    expect(
      [123456.emReais, 5.emReais, (-750).emReais],
      ['R\$ 1.234,56', 'R\$ 0,05', '-R\$ 7,50'],
    );
  });
}
