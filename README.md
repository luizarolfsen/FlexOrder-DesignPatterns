# FlexOrder-DesignPatterns
Exercício Prático: Refatoração de Sistema Legado com Padrões de Projeto - TF aula 09 Eng. Software

A correção do código legado segue as seguintes normas dos princípios SOLID:

- SRP (responsabilidade única): cada classe tem uma única responsabilidade, o código monolítico atribuia muitas funções à classe Pedido, o que dificultava sua alteração e manutenção.

- OCP (aberto-fechado): o uso da abstração permite que as classes estejam abertas para extensão e fechadas para modificação, permitindo adicionar subclasses sem alterar a classe mãe, como no caso de Pagamento(ABC) > PagamentoPix(Pagamento).
