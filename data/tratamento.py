import csv
import json

with open('lista_escolas.csv', mode='r', encoding='utf-8') as arquivo_csv:
    leitor = csv.DictReader(arquivo_csv)
    escolas_tratadas = []

    for linha in leitor:
        if "Ensino Médio" in linha["Etapas e Modalidade de Ensino Oferecidas"]:

            try:
                lat_texto = linha["Latitude"].strip()
                lng_texto = linha["Longitude"].strip()

                lat = float(lat_texto)
                lng = float(lng_texto)

                dados_limpos = {
                    "nome": linha["Escola"],
                    "municipio": linha["Município"],
                    "rede": linha["Dependência Administrativa"],
                    "lat": lat,
                    "lng": lng
                }
                escolas_tratadas.append(dados_limpos)
            except ValueError:
                continue

with open('escolas_dados.js', 'w', encoding='utf-8') as arquivo_js:
    arquivo_js.write(f"const listaEscolas = {json.dumps(escolas_tratadas, ensure_ascii=False, indent=4)};")

print("Tratamento concluído com sucesso!")