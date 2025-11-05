from abc import ABC, abstractmethod

class Desconto(ABC):
    @abstractmethod
    def aplicar(self, valor_base):
        pass

class DescontoPix(Desconto):
    def aplicar(self, valor_base):
        if valor_base > 500:
            print("Aplicando 10% de desconto para pedidos grandes.")
            return valor_base * 0.90
        print("Aplicando 5% de desconto PIX.")
        return valor_base * 0.95

class SemDesconto(Desconto):
    def aplicar(self, valor_base):
        return valor_base


class Frete(ABC):
    @abstractmethod
    def calcular(self, valor):
        pass

class FreteNormal(Frete):
    def calcular(self, valor):
        custo = valor * 0.05
        print(f"Frete Normal: R${custo:.2f}")
        return custo

class FreteExpresso(Frete):
    def calcular(self, valor):
        custo = valor * 0.10 + 15.00
        print(f"Frete Expresso (com taxa): R${custo:.2f}")
        return custo

class FreteTeletransporte(Frete):
    def calcular(self, valor):
        custo = 50.00
        print(f"Frete Teletransporte: R${custo:.2f}")
        return custo


class Pagamento(ABC):
    @abstractmethod
    def processar(self, valor_final):
        pass

class PagamentoCredito(Pagamento):
    def processar(self, valor_final):
        print(f"Processando R${valor_final:.2f} via Cartão de Crédito...")
        if valor_final < 1000:
            print("   -> Pagamento com Crédito APROVADO.")
            return True
        print("   -> Pagamento com Crédito REJEITADO (limite excedido).")
        return False

class PagamentoPix(Pagamento):
    def processar(self, valor_final):
        print(f"Processando R${valor_final:.2f} via PIX...")
        print("   -> Pagamento com PIX APROVADO (QR Code gerado).")
        return True

class PagamentoMana(Pagamento):
    def processar(self, valor_final):
        print(f"Processando R${valor_final:.2f} via Transferência de Mana...")
        print("   -> Pagamento com Mana APROVADO (requer 10 segundos de espera).")
        return True


class TaxaDecorator(ABC):
    @abstractmethod
    def aplicar(self, valor):
        pass

class TaxaEmbalagemPresente(TaxaDecorator):
    def aplicar(self, valor):
        taxa = 5.00
        print(f"Adicionando R${taxa:.2f} de Embalagem de Presente.")
        return valor + taxa

class SemTaxa(TaxaDecorator):
    def aplicar(self, valor):
        return valor


class Pedido:
    def __init__(self, itens, desconto, frete, pagamento, taxa):
        self.itens = itens
        self.desconto = desconto
        self.frete = frete
        self.pagamento = pagamento
        self.taxa = taxa

    def finalizar_compra(self):
        valor_base = sum(item['valor'] for item in self.itens)
        print(f"\nValor base do pedido: R${valor_base:.2f}")
        valor_com_desconto = self.desconto.aplicar(valor_base)
        custo_frete = self.frete.calcular(valor_com_desconto)
        valor_final = valor_com_desconto + custo_frete
        valor_final = self.taxa.aplicar(valor_final)
        print(f"\nValor final a pagar: R${valor_final:.2f}")
        sucesso = self.pagamento.processar(valor_final)
        if sucesso:
            print("\n✅ Pedido finalizado com sucesso e registrado no estoque.")
            print("Emitindo nota fiscal (subsistema oculto).")
        else:
            print("\n❌ Falha no pagamento. Pedido cancelado.")


if __name__ == "__main__":
    itens1 = [
        {'nome': 'Capa da Invisibilidade', 'valor': 150.0},
        {'nome': 'Poção de Voo', 'valor': 80.0}
    ]
    pedido1 = Pedido(
        itens1,
        desconto=DescontoPix(),
        frete=FreteNormal(),
        pagamento=PagamentoPix(),
        taxa=SemTaxa()
    )
    pedido1.finalizar_compra()

    print("\n--- Próximo Pedido ---")

    itens2 = [
        {'nome': 'Cristal Mágico', 'valor': 600.0}
    ]
    pedido2 = Pedido(
        itens2,
        desconto=DescontoPix(),
        frete=FreteExpresso(),
        pagamento=PagamentoCredito(),
        taxa=TaxaEmbalagemPresente()
    )
    pedido2.finalizar_compra()
