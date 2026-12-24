/// Estado de uma tela que busca dados: a tela desenha cada caso (switch exaustivo).
sealed class Carga<T> {
  const Carga();
}

class Carregando<T> extends Carga<T> {
  const Carregando();
}

class Falhou<T> extends Carga<T> {
  final String mensagem;
  const Falhou(this.mensagem);
}

class Vazio<T> extends Carga<T> {
  const Vazio();
}

class Pronto<T> extends Carga<T> {
  final T dados;
  const Pronto(this.dados);
}
