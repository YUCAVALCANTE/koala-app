// Tela inicial (tarefa 6 do projeto final): cabe em 320 px com letra a 200%, lista preguiçosa, botões com rótulo.
import 'package:material_ui/material_ui.dart';

import '../dados/api_kora.dart';
import 'cadastro.dart';
import 'horarios.dart';
import 'loja.dart';

class InicioKora extends StatelessWidget {
  const InicioKora({super.key, required this.api});
  final ApiKora api;

  void _abrir(BuildContext context, Widget tela) {
    Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => tela));
  }

  @override
  Widget build(BuildContext context) {
    final servicos = [
      (
        Icons.bakery_dining,
        'Padaria',
        'Encomende o pão do dia',
        LojaTela(api: api, loja: 'padaria', titulo: 'Padaria'),
      ),
      (
        Icons.local_pharmacy,
        'Farmácia',
        'Remédios e soro',
        LojaTela(api: api, loja: 'farmacia', titulo: 'Farmácia'),
      ),
      (
        Icons.directions_bus,
        'Ônibus 110',
        'Horários de hoje',
        HorariosTela(api: api),
      ),
      (
        Icons.local_hospital,
        'Posto de saúde',
        'Cadastro para consulta',
        const CadastroTela(),
      ),
    ];
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          'Serviços de Kora',
          maxLines: 1,
          overflow: TextOverflow.ellipsis,
        ),
      ),
      body: SafeArea(
        child: CustomScrollView(
          slivers: [
            const SliverPadding(
              padding: EdgeInsets.fromLTRB(16, 16, 16, 8),
              sliver: SliverToBoxAdapter(
                child: Text(
                  'Bom dia! O que você precisa hoje?',
                  style: TextStyle(fontSize: 18),
                ),
              ),
            ),
            SliverList.builder(
              itemCount: servicos.length,
              itemBuilder: (context, i) {
                final (icone, nome, detalhe, tela) = servicos[i];
                return Card(
                  margin: const EdgeInsets.symmetric(
                    horizontal: 16,
                    vertical: 6,
                  ),
                  child: ListTile(
                    leading: ExcludeSemantics(child: Icon(icone)),
                    title: Text(nome),
                    subtitle: Text(detalhe),
                    trailing: const Icon(Icons.chevron_right),
                    minVerticalPadding: 12,
                    onTap: () => _abrir(context, tela),
                  ),
                );
              },
            ),
          ],
        ),
      ),
    );
  }
}
