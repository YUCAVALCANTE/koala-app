// Rotas com go_router: duas abas (Início e Pedidos) que guardam o próprio estado (StatefulShellRoute),
// e o deep link /pedidos/:id. A configuração de deep link do Android (intent-filter com autoVerify e
// assetlinks.json) e do iOS (Associated Domains) está no TRILHA.md.
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import 'dados/api_kora.dart';
import 'l10n/app_localizations.dart';
import 'telas/inicio.dart';
import 'telas/pedidos.dart';

GoRouter criarRotas({
  required ApiKora api,
  required RegistroPedidos registro,
  String inicial = '/inicio',
}) {
  return GoRouter(
    initialLocation: inicial,
    routes: [
      StatefulShellRoute.indexedStack(
        builder: (context, state, shell) => _Abas(shell: shell),
        branches: [
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/inicio',
                builder: (context, state) => InicioKora(api: api),
              ),
            ],
          ),
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/pedidos',
                builder: (context, state) => PedidosTela(registro: registro),
                routes: [
                  GoRoute(
                    path: ':id',
                    builder: (context, state) => PedidoTela(
                      id: state.pathParameters['id'] ?? '',
                      registro: registro,
                    ),
                  ),
                ],
              ),
            ],
          ),
        ],
      ),
    ],
  );
}

class _Abas extends StatelessWidget {
  const _Abas({required this.shell});
  final StatefulNavigationShell shell;

  @override
  Widget build(BuildContext context) {
    final t = AppLocalizations.of(context);
    return Scaffold(
      body: shell,
      bottomNavigationBar: NavigationBar(
        selectedIndex: shell.currentIndex,
        // tocar de novo na aba atual volta ao começo dela, como nos apps grandes
        onDestinationSelected: (i) =>
            shell.goBranch(i, initialLocation: i == shell.currentIndex),
        destinations: [
          NavigationDestination(
            icon: const Icon(Icons.home_outlined),
            label: t.abaInicio,
          ),
          NavigationDestination(
            icon: const Icon(Icons.receipt_long_outlined),
            label: t.abaPedidos,
          ),
        ],
      ),
    );
  }
}
