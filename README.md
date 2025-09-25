🛒 E-commerce Simples com Django
Este é um projeto de e-commerce construído com o framework Django. O objetivo é demonstrar o desenvolvimento de uma aplicação web completa, cobrindo desde a gestão de produtos e carrinho de compras até um fluxo de checkout funcional com diferentes métodos de pagamento.

🚀 Funcionalidades Chave
Sistema de Carrinho: Adição e remoção de produtos, com persistência para usuários autenticados e sessões anônimas.

Fluxo de Checkout: Um processo de compra em etapas, abrangendo informações de entrega, seleção e processamento de pagamento.

Integração de Pagamento Simulada: Simulação de processamento de pagamentos via PIX, Boleto e Cartão de Crédito/Débito, com atualização de status do pedido.

Gerenciamento de Estoque: Lógica para a redução automática da quantidade de produtos no estoque após a confirmação de um pagamento.

Área de Pedidos do Cliente: Uma seção dedicada onde o usuário pode visualizar o histórico de seus pedidos e respectivos detalhes.

Validação de Formulários: Utilização do sistema de Django Forms para validação de dados de entrada, como informações de contato e do cartão de crédito.

🛠️ Tecnologias Utilizadas
Backend: Python 3.x, Django

Frontend: HTML, CSS (Bootstrap 5)

Banco de Dados: SQLite3 (padrão do Django)

Gerenciamento de Dependências: pip e requirements.txt

Versionamento: Git e GitHub

⚙️ Instruções de Instalação e Execução
Para rodar este projeto localmente, siga os passos abaixo no seu terminal.

Clone o Repositório:

git clone [https://github.com/Mayke831/Meu-ecommerce]
cd meu-ecommerce1

Crie e Ative o Ambiente Virtual:

# No Windows:
python -m venv venv
venv\Scripts\activate

# No macOS/Linux:
python3 -m venv venv
source venv/bin/activate

Instale as Dependências:

pip install -r requirements.txt

Execute as Migrações do Banco de Dados:

python manage.py migrate

Crie um Superusuário (opcional):

python manage.py createsuperuser

Inicie o Servidor de Desenvolvimento:

python manage.py runserver

O aplicativo estará disponível em http://127.0.0.1:8000/.
