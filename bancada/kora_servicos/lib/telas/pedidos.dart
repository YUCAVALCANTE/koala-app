// Aba de pedidos. O link https://kora.example/pedidos/P-101 (ou kora://pedidos/P-101) abre direto o pedido:
// o go_router lê o :id do caminho. Um id fora do formato não quebra a tela: mostra uma mensagem.
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import '../l10n/app_localizations.dart';

/// Protocolos dos pedidos já enviados (no app, vem do EnvioDePedidos; nos testes, uma lista pronta).
class RegistroPedidos extends ChangeNotifier {
  RegistroPedidos([List<String> iniciais = const []])
    : _protocolos = [...iniciais];
  final List<String> _protocolos;
  List<String> get protocolos => List.unmodifiable(_protocolos);
  void registrar(String protocolo) {
    if (_protocolos.contains(protocolo)) return;
    _protocolos.add(protocolo);
    notifyListeners();
  }
}

final _formatoProtocolo = RegExp(r'^P-\d{1,9}$');

class PedidosTela extends StatelessWidget {
  const PedidosTela({super.key, required this.registro});
  final RegistroPedidos registro;

  @override
  Widget build(BuildContext context) {
    final t = AppLocalizations.of(context);
    // cada aba tem o próprio Scaffold: o ListTile precisa de um Material por baixo para o efeito do toque
    return Scaffold(
      appBar: AppBar(title: Text(t.abaPedidos)),
      body: ListenableBuilder(
        listenable: registro,
        builder: (context, _) {
          final lista = registro.protocolos;
          return ListView.builder(
            itemCount: lista.length + 1,
            itemBuilder: (context, i) => i == 0
                ? Padding(
                    padding: const EdgeInsets.all(16),
                    child: Text(t.pedidosAbertos(lista.length)),
                  )
                : ListTile(
                    title: Text(t.pedidoTitulo(lista[i - 1])),
                    trailing: const Icon(Icons.chevron_right),
                    onTap: () => context.go(
                      '/pedidos/${Uri.encodeComponent(lista[i - 1])}',
                    ),
                  ),
          );
        },
      ),
    );
  }
}

class PedidoTela extends StatelessWidget {
  const PedidoTela({super.key, required this.id, required this.registro});
  final String id;
  final RegistroPedidos registro;

  @override
  Widget build(BuildContext context) {
    final t = AppLocalizations.of(context);
    final valido =
        _formatoProtocolo.hasMatch(id) && registro.protocolos.contains(id);
    return Scaffold(
      appBar: AppBar(title: Text(valido ? t.pedidoTitulo(id) : t.abaPedidos)),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Text(valido ? t.pedidoTitulo(id) : t.pedidoNaoEncontrado),
      ),
    );
  }
}
