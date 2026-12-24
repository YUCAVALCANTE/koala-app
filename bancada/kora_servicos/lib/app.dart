import 'package:material_ui/material_ui.dart';

import 'dados/api_kora.dart';
import 'telas/inicio.dart';

const azulKora = Color(0xFF2D4F8F);
const coralKora = Color(
  0xFFB8402A,
); // coral escuro: 5,5:1 sobre branco, passa no contraste de texto

class KoraApp extends StatelessWidget {
  const KoraApp({super.key, required this.api});
  final ApiKora api;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Serviços de Kora',
      debugShowCheckedModeBanner: false,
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
      home: InicioKora(api: api),
    );
  }
}
