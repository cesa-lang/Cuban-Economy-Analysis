import os
import json

# Obtener el diccionario del archivo .json:
def get_data(name:str):
    json_route = os.path.join("C:\DATA SCIENCE AND PHYLOSOPHY\INVESTIGATIONS\CUBAN ECONOMY ANALYSIS\JSON",name)
    with open(json_route,"r",encoding = "utf-8") as content:
        data = json.load(content)
    return data

# Calcular la media:
def mean(data:list[float]):
    return sum(data)/len(data)

# Calcular mediana:
def median(data:list[float]):
    if len(data) % 2 == 1:
        return data[int(len(data)/2)]
    else:
        return (data[int(len(data)/2)] + data[int(len(data)/2 - 1)])/2
    
# Calcular desviación estándar:
def deviation(data:list[float]):
    m = mean(data)
    dif_squares = [(x - m) ** 2 for x in data]
    return round((sum(dif_squares)/len(dif_squares)) ** (1/2),2)

# Inducir la desviación:
def induce_deviation(data:dict[str:dict[str:int]],start:int,end:int):
    data = {key:asignment for i,(key,asignment) in enumerate(data.items()) if i >= start and i <= end}
    storage_dict = {}
    for sector in data:
        storage_list = []
        for year in data[sector]:
            storage_list.append(data[sector][year])
        dev = deviation(storage_list)
        storage_dict[sector] = dev
    return storage_dict

# Cálculo del saldo fiscal:
def fiscal_balance(incomings:list[float],expendings:list[float]):
    return [income - expending for income, expending in zip(incomings,expendings)]

# Obtener cantidad de MIPYMES por especialidad:
def get_mipymes(sector:str,year:int):
    data = get_data("MIPYMES por provincia y especialidad.json")
    quantity = 0
    for province in data["2022"]:
        quantity += data["2022"][province][sector]
    return quantity

# Conseguir los PIB anuales por sector:
def get_sect_pib(sector:str,file:str):
    return [get_data(file)[sector][year] for year in get_data(file)[sector].keys()]

# Calcular el deflactor por años dados:
def sectorial_deflator(sector:str,many:int):
    sect_corr_pib = get_sect_pib(sector,"PIB a corrientes por sector.json")
    sect_const_pib = get_sect_pib(sector,"PIB a constantes por sector.json")

    years = [year for year in range(2022 - many + 1,2023)]
    deflators_dict = {year:round((corr_pib/const_pib)*100,1) for year,corr_pib,const_pib in zip(years,sect_corr_pib[len(sect_corr_pib) - many:],sect_const_pib[len(sect_const_pib) - many:])}
    return deflators_dict