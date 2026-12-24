import 'package:material_ui/material_ui.dart';

import '../dados/modelos.dart';
import '../dominio/carrinho.dart';
import '../dominio/dinheiro.dart';

/// Linha de um produto com os botões de pôr e tirar do carrinho (os testes da tarefa 7 olham este widget).
class ContadorProduto extends StatelessWidget {
  const ContadorProduto({
    super.key,
    required this.produto,
    required this.quantidade,
    required this.aoMudar,
  });
  final Produto produto;
  final int quantidade;
  final ValueChanged<int> aoMudar;

  @override
  Widget build(BuildContext context) {
    return ListTile(
      title: Text(produto.nome),
      subtitle: Text(
        quantidade == 0
            ? produto.precoCentavos.emReais
            : '$quantidade no carrinho · ${(produto.precoCentavos * quantidade).emReais}',
      ),
      trailing: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          IconButton(
            icon: const Icon(Icons.remove),
            tooltip: 'Tirar ${produto.nome}',
            onPressed: quantidade > 0 ? () => aoMudar(quantidade - 1) : null,
          ),
          IconButton(
            icon: const Icon(Icons.add),
            tooltip: 'Adicionar ${produto.nome}',
            onPressed: quantidade < Carrinho.maximoPorProduto
                ? () => aoMudar(quantidade + 1)
                : null,
          ),
        ],
      ),
    );
  }
}
