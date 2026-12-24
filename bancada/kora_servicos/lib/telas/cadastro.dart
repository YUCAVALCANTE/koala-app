import 'package:material_ui/material_ui.dart';

import '../dominio/cadastro.dart';

class CadastroTela extends StatefulWidget {
  const CadastroTela({super.key});

  @override
  State<CadastroTela> createState() => _CadastroTelaState();
}

class _CadastroTelaState extends State<CadastroTela> {
  final _form = GlobalKey<FormState>();
  final _nome = TextEditingController();
  final _cpf = TextEditingController();
  final _telefone = TextEditingController();

  @override
  void dispose() {
    _nome.dispose();
    _cpf.dispose();
    _telefone.dispose();
    super.dispose();
  }

  void _salvar() {
    if (_form.currentState?.validate() ?? false) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text(
            'Cadastro pronto. Agora é só escolher o horário da consulta.',
          ),
        ),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Posto de saúde')),
      body: Form(
        key: _form,
        // valida quando a pessoa sai do campo, não a cada tecla
        autovalidateMode: AutovalidateMode.onUnfocus,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            TextFormField(
              controller: _nome,
              decoration: const InputDecoration(labelText: 'Nome completo'),
              textInputAction: TextInputAction.next,
              autofillHints: const [AutofillHints.name],
              validator: (v) => (v ?? '').trim().length < 3
                  ? 'Escreva seu nome completo.'
                  : null,
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _cpf,
              decoration: const InputDecoration(
                labelText: 'CPF',
                hintText: '000.000.000-00',
              ),
              keyboardType: TextInputType.number,
              textInputAction: TextInputAction.next,
              validator: (v) => cpfValido(v ?? '')
                  ? null
                  : 'CPF inválido. Confira os 11 números.',
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _telefone,
              decoration: const InputDecoration(
                labelText: 'Celular',
                hintText: '(11) 98765-4321',
              ),
              keyboardType: TextInputType.phone,
              autofillHints: const [AutofillHints.telephoneNumber],
              inputFormatters: [MascaraTelefoneFormatter()],
              validator: (v) => telefoneValido(v ?? '')
                  ? null
                  : 'Telefone inválido. Use DDD e número.',
            ),
            const SizedBox(height: 24),
            FilledButton(
              onPressed: _salvar,
              child: const Text('Salvar cadastro'),
            ),
          ],
        ),
      ),
    );
  }
}
