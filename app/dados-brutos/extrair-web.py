import json
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def extract_pro_sangue_estoque():
    url = "https://prosangue.sp.gov.br/reqestoque/posicao_estoque.php"
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    try:
        driver.get(url)
        wait = WebDriverWait(driver, 30)
        itens = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "#estoque-container .tipo-item")
            )
        )

        estoque_data = []
        for item in itens:
            tipo = item.find_element(By.CLASS_NAME, "tipo-sanguineo").text.strip()
            status = item.find_element(By.CLASS_NAME, "status-texto").text.strip()
            estoque_data.append({
                "tipo_sanguineo": tipo,
                "status": status.upper(),
                "hemocentro": "Fundação Pró-Sangue SP"
            })

        atualizado_em = driver.find_element(
            By.ID, "data-atualizacao"
        ).text.strip()

        return {
            "fonte": "Fundação Pró-Sangue SP",
            "atualizado_em": atualizado_em,
            "estoque": estoque_data
        }
    finally:
        driver.quit()


if __name__ == "__main__":
    dados = extract_pro_sangue_estoque()
    output_path = Path(__file__).with_name("estoque_prosangue.json")
    with output_path.open("w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)
    print(f"Dados extraídos com sucesso para: {output_path}")