import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import 'dados/api_kora.dart';
import 'l10n/app_localizations.dart';
import 'rotas.dart';
import 'telas/pedidos.dart';

const azulKora = Color(0xFF2D4F8F);
const coralKora = Color(
  0xFFA8391F,
); // coral escuro: 6,4:1 sobre branco, passa no contraste de texto

class KoraApp extends StatefulWidget {
  const KoraApp({
    super.key,
    required this.api,
    this.registro,
    this.inicial = '/inicio',
  });
  final ApiKora api;
  final RegistroPedidos? registro;
  final String inicial;

  @override
  State<KoraApp> createState() => _KoraAppState();
}

class _KoraAppState extends State<KoraApp> {
  // o GoRouter é criado uma vez só: recriar no build perderia a pilha e o estado das abas
  late final RegistroPedidos _registro = widget.registro ?? RegistroPedidos();
  late final GoRouter _rotas = criarRotas(
    api: widget.api,
    registro: _registro,
    inicial: widget.inicial,
  );

  @override
  void dispose() {
    _rotas.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      onGenerateTitle: (context) => AppLocalizations.of(context).tituloApp,
      debugShowCheckedModeBanner: false,
      localizationsDelegates: AppLocalizations.localizationsDelegates,
      supportedLocales: AppLocalizations.supportedLocales,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: azulKora,
          secondary: coralKora,
        ),
      ),
      darkTheme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: azulKora,
          brightness: Brightness.dark,
        ),
      ),
      routerConfig: _rotas,
    );
  }
}
