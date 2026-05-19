# csv-to-xlsx-or-else (FOR SYSTEMS)

Uma ferramenta de conversão entre **CSV ↔ XLSX**, feita para automação e integração com sistemas (principalmente back-end).

---

## 🚀 Como usar (após clonar o repositório)

Depois de baixar o projeto, procure o arquivo `config.json` na raiz do repositório. Ele contém a configuração da ferramenta.

---

## ⚙️ Exemplo de `config.json`

![exemplo](image.png)

---

## 📌 Configurações

### input_file
Caminho ou nome do arquivo de entrada.

Exemplo:
```text
dados.csv
```

---

### input_format
Formato do arquivo de entrada.

Valores aceitos:
- `"csv"`
- `"xlsx"`

Exemplo:
```json
"input_format": "csv"
```

---

### output_format
Formato desejado na saída.

Valores aceitos:
- `"csv"`
- `"xlsx"`

Exemplo:
```json
"output_format": "xlsx"
```

---

## ⚠️ Importante

Se o `config.json` não estiver configurado corretamente ou não existir, a ferramenta irá retornar erro e interromper a execução.

---

## 🔧 Exemplo completo

### Entrada:
```text
dados.csv
```

### Config:
```json
{
  "input_file": "dados.csv",
  "input_format": "csv",
  "output_format": "xlsx"
}
```

### Saída:
```text
dados.xlsx
```

---

## 💡 Nota técnica

Essa ferramenta foi feita para integração com sistemas automatizados (back-end, workers, scripts de automação), podendo ser chamada via CLI ou stdin dependendo da implementação.