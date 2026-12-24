// ViewModel da tela de horários (tarefa 3 do projeto final).
import 'dart:async';

import 'package:material_ui/material_ui.dart';

import '../dados/api_kora.dart';
import '../dados/modelos.dart';
import 'carga.dart';

class HorariosViewModel extends ChangeNotifier {
  HorariosViewModel(this._api, {this.linha = '110'});
  final ApiKora _api;
  final String linha;

  Carga<List<Horario>> estado = const Carregando();
  Future<void>? _emAndamento;
  bool _descartado = false;
  bool get descartado => _descartado;

  /// Dois toques seguidos esperam a mesma busca, em vez de chamar a API duas vezes.
  Future<void> carregar() =>
      _emAndamento ??= _buscar().whenComplete(() => _emAndamento = null);

  Future<void> _buscar() async {
    _mudar(const Carregando());
    Carga<List<Horario>> novo;
    try {
      final lista = [...await _api.horarios(linha)]
        ..sort((a, b) => a.saida.compareTo(b.saida));
      novo = lista.isEmpty ? const Vazio() : Pronto(lista);
    } on Exception {
      // o detalhe técnico vai para o registro de falhas (Crashlytics, por exemplo), não para o morador
      novo = const Falhou(
        'Não deu para buscar os horários. Confira a internet e toque em Tentar de novo.',
      );
    }
    _mudar(novo);
  }

  void _mudar(Carga<List<Horario>> novo) {
    if (_descartado) return; // a pessoa já saiu da tela
    estado = novo;
    notifyListeners();
  }

  Future<void> tentarDeNovo() => carregar();

  @override
  void dispose() {
    _descartado = true;
    super.dispose();
  }
}
