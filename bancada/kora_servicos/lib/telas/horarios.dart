import 'package:material_ui/material_ui.dart';

import '../dados/api_kora.dart';
import 'carga.dart';
import 'horarios_view_model.dart';

String hm(DateTime d) =>
    '${d.hour.toString().padLeft(2, '0')}:${d.minute.toString().padLeft(2, '0')}';

class HorariosTela extends StatefulWidget {
  const HorariosTela({super.key, required this.api});
  final ApiKora api;

  @override
  State<HorariosTela> createState() => _HorariosTelaState();
}

class _HorariosTelaState extends State<HorariosTela> {
  // criado uma vez no State, nunca no build
  late final HorariosViewModel _vm = HorariosViewModel(widget.api)..carregar();

  @override
  void dispose() {
    _vm.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Ônibus 110'),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            tooltip: 'Atualizar horários',
            onPressed: _vm.carregar,
          ),
        ],
      ),
      body: ListenableBuilder(
        listenable: _vm,
        builder: (context, _) => switch (_vm.estado) {
          Carregando() => const Center(
            child: CircularProgressIndicator(
              semanticsLabel: 'Carregando horários',
            ),
          ),
          Vazio() => const Center(
            child: Padding(
              padding: EdgeInsets.all(24),
              child: Text('Não há mais saídas hoje.'),
            ),
          ),
          Falhou(:final mensagem) => Center(
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(mensagem, textAlign: TextAlign.center),
                  const SizedBox(height: 16),
                  FilledButton(
                    onPressed: _vm.tentarDeNovo,
                    child: const Text('Tentar de novo'),
                  ),
                ],
              ),
            ),
          ),
          Pronto(:final dados) => ListView.builder(
            itemCount: dados.length,
            itemBuilder: (context, i) => ListTile(
              leading: const Icon(Icons.directions_bus),
              title: Text('Saída às ${hm(dados[i].saida)}'),
              subtitle: Text('Linha ${dados[i].linha}'),
            ),
          ),
        },
      ),
    );
  }
}
