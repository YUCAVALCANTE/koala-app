import 'package:material_ui/material_ui.dart';

import '../dados/api_kora.dart';
import '../dados/envio_de_pedidos.dart';
import '../dados/modelos.dart';
import '../dominio/carrinho.dart';
import '../dominio/dinheiro.dart';
import 'carga.dart';
import 'contador_produto.dart';

/// Padaria ou farmácia: lista de produtos, carrinho e envio do pedido.
class LojaTela extends StatefulWidget {
  const LojaTela({
    super.key,
    required this.api,
    required this.loja,
    required this.titulo,
    this.envio,
  });
  final ApiKora api;
  final String loja;
  final String titulo;
  final EnvioDePedidos? envio;

  @override
  State<LojaTela> createState() => _LojaTelaState();
}

class _LojaTelaState extends State<LojaTela> {
  Carga<List<Produto>> _produtos = const Carregando();
  Carrinho _carrinho = const Carrinho();
  late final EnvioDePedidos _envio = widget.envio ?? EnvioDePedidos(widget.api);
  bool _enviando = false;

  @override
  void initState() {
    super.initState();
    _carregar();
  }

  Future<void> _carregar() async {
    setState(() => _produtos = const Carregando());
    try {
      final lista = await widget.api.produtos(widget.loja);
      if (!mounted) return;
      setState(() => _produtos = lista.isEmpty ? const Vazio() : Pronto(lista));
    } on Exception {
      if (!mounted) return;
      setState(
        () => _produtos = const Falhou(
          'Não deu para abrir a loja. Toque em Tentar de novo.',
        ),
      );
    }
  }

  void _mudar(Produto p, int quantidade) {
    setState(() {
      final atual = _carrinho.quantidadeDe(p.id);
      _carrinho = quantidade > atual
          ? _carrinho.adicionar(p, quantidade - atual)
          : _carrinho.remover(p.id, atual - quantidade);
    });
  }

  Future<void> _enviar() async {
    setState(() => _enviando = true);
    final pedido = Pedido(
      '${widget.loja}-${DateTime.now().millisecondsSinceEpoch}',
      _carrinho.total(),
    );
    final r = await _envio.enviar(pedido);
    if (!mounted) return;
    final aviso = switch (r) {
      Enviado(:final protocolo) => 'Pedido enviado. Protocolo $protocolo.',
      NaFila() => 'Sem internet agora: o pedido fica guardado e sai quando a rede voltar.',
      Recusado() => 'A loja recusou o pedido. Confira os itens.',
    };
    setState(() {
      _enviando = false;
      if (r is! Recusado) _carrinho = const Carrinho();
    });
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(aviso)));
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(widget.titulo)),
      body: switch (_produtos) {
        Carregando() => const Center(
          child: CircularProgressIndicator(
            semanticsLabel: 'Carregando produtos',
          ),
        ),
        Vazio() => const Center(child: Text('Nada à venda agora.')),
        Falhou(:final mensagem) => Center(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Padding(
                padding: const EdgeInsets.all(16),
                child: Text(mensagem, textAlign: TextAlign.center),
              ),
              FilledButton(
                onPressed: _carregar,
                child: const Text('Tentar de novo'),
              ),
            ],
          ),
        ),
        Pronto(:final dados) => ListView.builder(
          itemCount: dados.length,
          itemBuilder: (context, i) => ContadorProduto(
            produto: dados[i],
            quantidade: _carrinho.quantidadeDe(dados[i].id),
            aoMudar: (q) => _mudar(dados[i], q),
          ),
        ),
      },
      bottomNavigationBar: _carrinho.itens.isEmpty
          ? null
          : SafeArea(
              child: Padding(
                padding: const EdgeInsets.all(12),
                child: Wrap(
                  spacing: 12,
                  runSpacing: 8,
                  crossAxisAlignment: WrapCrossAlignment.center,
                  children: [
                    Text(
                      'Total ${_carrinho.total().emReais}',
                      style: Theme.of(context).textTheme.titleMedium,
                    ),
                    FilledButton(
                      onPressed: _enviando ? null : _enviar,
                      child: Text(_enviando ? 'Enviando…' : 'Enviar pedido'),
                    ),
                  ],
                ),
              ),
            ),
    );
  }
}
