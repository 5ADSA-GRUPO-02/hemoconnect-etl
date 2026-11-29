# 1. Criar o ambiente virtual venv na pasta etl/
python -m venv venv

# 2. Ativar no Windows PowerShell:
.\venv\Scripts\Activate.ps1
# ou no CMD:
.\venv\Scripts\activate.bat
# ou
.\venv\Scripts\activate

# 3. Instalar as dependências do ETL:
pip install -r requirements.txt

# 4. Rodar o pipeline ETL:
python .\app\main.py
