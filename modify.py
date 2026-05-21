import re

input_file = r"C:\Users\mcald\.gemini\antigravity\brain\d3b11be2-75d5-43a4-aef9-30cb18336fcb\.system_generated\steps\4\content.md"
output_file = r"c:\Users\mcald\Downloads\rocks\index.html"

with open(input_file, "r", encoding="utf-8") as f:
    content = f.read()

# Extract from <!DOCTYPE html> to the end
html_start = content.find("<!DOCTYPE html>")
if html_start != -1:
    html_content = content[html_start:]
else:
    html_content = content

# Fix relative URLs
html_content = html_content.replace('href="/wp-content/', 'href="https://rockstonetravels.com/wp-content/')
html_content = html_content.replace('src="/wp-content/', 'src="https://rockstonetravels.com/wp-content/')
html_content = html_content.replace('data-src="/wp-content/', 'data-src="https://rockstonetravels.com/wp-content/')
html_content = html_content.replace('data-srcset="/wp-content/', 'data-srcset="https://rockstonetravels.com/wp-content/')

# 1. Hero Icons legibility
# The hero items are <div class="hero-items"><h5 class="hero-item">...</h5>
# We can inject some inline CSS or modify the class.
style_to_inject = """
<style>
.hero-item {
    background-color: rgba(0, 0, 0, 0.6) !important;
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    border-radius: 10px;
    padding: 10px 15px !important;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.8);
}
.card-exp-info {
    display: flex;
    flex-direction: column;
}
.card-exp-btn {
    margin-top: auto;
}
.service-details {
    margin: 15px 0;
    padding: 0;
    list-style: none;
    font-size: 14px;
    color: #444;
}
.service-details li {
    margin-bottom: 5px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.service-details svg {
    width: 18px;
    height: 18px;
    color: #CC6223;
}
.price-tag-inline {
    font-size: 18px;
    font-weight: bold;
    color: #CC6223;
    margin-bottom: 10px;
    display: block;
}
.bodegas-txt {
    font-size: 13px;
    color: #555;
    margin-bottom: 10px;
}
.ta-badge {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: #fff;
    padding: 10px 20px;
    border-radius: 30px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    margin-top: 15px;
    text-decoration: none;
    color: #333;
    font-weight: 600;
}
</style>
</head>
"""
html_content = html_content.replace("</head>", style_to_inject)

# 2. Change Alta Montanha Photo
html_content = html_content.replace('data-src="https://rockstonetravels.com/wp-content/uploads/2026/02/Grupo-6468.png"', 'data-src="https://images.unsplash.com/photo-1616423640778-28d1b53229bd?auto=format&fit=crop&w=622&q=80"')
html_content = html_content.replace('data-src="https://rockstonetravels.com/wp-content/uploads/2026/02/ENOTURISMO.png"', 'data-src="https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?auto=format&fit=crop&w=530&q=80"')

# 3. Change Bodegas to Vinícolas for Brazil + Prices + Details
# Card 1: Bodegas & Degustações Privativas
hero_icon_clock = '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" /></svg>'
hero_icon_check = '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" /></svg>'
hero_icon_hotel = '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" d="M2.25 21h19.5m-18-18v18m10.5-18v18m6-13.5V21M6.75 6.75h.75m-.75 3h.75m-.75 3h.75m3-6h.75m-.75 3h.75m-.75 3h.75M6.75 21v-3.375c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125V21M3 3h12m-.75 4.5H21m-3.75 3.75h.008v.008h-.008v-.008Zm0 3h.008v.008h-.008v-.008Zm0 3h.008v.008h-.008v-.008Z" /></svg>'

details_vinicolas = f'''
<span class="price-tag-inline">USD 145</span>
<p class="bodegas-txt"><strong>Vinícolas:</strong> Catena Zapata, Casa Vigil, Salentein, Piedra Infinita, etc.</p>
<ul class="service-details">
    <li title="bodegas Mendoza tour">{hero_icon_clock} <span>Duração: 6 a 7 horas</span></li>
    <li>{hero_icon_check} <span>Inclui: Degustações e Almoço</span></li>
    <li>{hero_icon_hotel} <span>Saída desde hotel</span></li>
</ul>
'''
html_content = re.sub(r'(<p class="card-exp-title">Bodegas & Degustações Privativas</p>)(.*?)(<p class="card-exp-hr">.*?)</p>', r'<p class="card-exp-title">Vinícolas & Degustações Privativas</p>\2' + details_vinicolas, html_content, flags=re.DOTALL)

details_montanha = f'''
<span class="price-tag-inline">USD 140</span>
<ul class="service-details">
    <li>{hero_icon_clock} <span>Duração: 8 a 10 horas</span></li>
    <li>{hero_icon_check} <span>Inclui: Café da manhã e Almoço</span></li>
    <li>{hero_icon_hotel} <span>Saída desde hotel</span></li>
</ul>
'''
html_content = re.sub(r'(<p class="card-exp-title">Alta Montanha</p>)(.*?)(<p class="card-exp-hr">.*?)</p>', r'\1\2' + details_montanha, html_content, flags=re.DOTALL)

details_city = f'''
<span class="price-tag-inline">USD 35</span>
<ul class="service-details">
    <li>{hero_icon_clock} <span>Duração: 3 a 4 horas</span></li>
    <li>{hero_icon_check} <span>Inclui: Passeio guiado</span></li>
    <li>{hero_icon_hotel} <span>Saída desde hotel</span></li>
</ul>
'''
html_content = re.sub(r'(<p class="card-exp-title">Mendoza Autêntica</p>)(.*?)(<p class="card-exp-hr">.*?)</p>', r'\1\2' + details_city, html_content, flags=re.DOTALL)

details_termas = f'''
<span class="price-tag-inline">USD 135</span>
<ul class="service-details">
    <li>{hero_icon_clock} <span>Duração: 6 a 7 horas</span></li>
    <li>{hero_icon_check} <span>Inclui: Entrada no spa e almoço</span></li>
    <li>{hero_icon_hotel} <span>Saída desde hotel</span></li>
</ul>
'''
html_content = re.sub(r'(<p class="card-exp-title">Spa e Águas Termais em Cacheuta</p>)(.*?)(<p class="card-exp-hr">.*?)</p>', r'\1\2' + details_termas, html_content, flags=re.DOTALL)

details_mesa = f'''
<span class="price-tag-inline">Consultar preço</span>
<ul class="service-details">
    <li>{hero_icon_clock} <span>Duração: 3 a 4 horas</span></li>
    <li>{hero_icon_check} <span>Inclui: Jantar gastronômico</span></li>
    <li>{hero_icon_hotel} <span>Saída desde hotel</span></li>
</ul>
'''
html_content = re.sub(r'(<p class="card-exp-title">Mesa Mendocina \(gastronomia & vinho\)</p>)(.*?)(<p class="card-exp-hr">.*?)</p>', r'\1\2' + details_mesa, html_content, flags=re.DOTALL)

details_balao = f'''
<span class="price-tag-inline">Consultar preço</span>
<ul class="service-details">
    <li>{hero_icon_clock} <span>Duração: 3 a 4 horas</span></li>
    <li>{hero_icon_check} <span>Inclui: Voo de balão</span></li>
    <li>{hero_icon_hotel} <span>Saída desde hotel</span></li>
</ul>
'''
html_content = re.sub(r'(<p class="card-exp-title">Balão ao Amanhecer</p>)(.*?)(<p class="card-exp-hr">.*?)</p>', r'\1\2' + details_balao, html_content, flags=re.DOTALL)


# 4. TripAdvisor links
ta_badge = '''
<div style="text-align:center; margin-top: 10px;">
<a href="https://www.tripadvisor.com.ar/Attraction_Review-g312781-d27142456-Reviews-Rockstone_Travels-Mendoza_Province_of_Mendoza_Cuyo.html" target="_blank" class="ta-badge">
    <img src="https://static.tacdn.com/img2/brand_refresh/Tripadvisor_lockup_horizontal_secondary_registered.svg" style="height:30px;" alt="TripAdvisor">
    <div>
        <span style="color:#34E0A1;">⭐⭐⭐⭐⭐</span><br>
        <span style="font-size:12px;">5.0 • 7 Opiniões Verificadas</span>
    </div>
</a>
</div>
'''
html_content = html_content.replace('<p class="rockstone-subtitles">Histórias reais de viajantes que viveram experiências inesquecíveis conosco</p>', '<p class="rockstone-subtitles">Histórias reais de viajantes que viveram experiências inesquecíveis conosco</p>' + ta_badge)

# Fix possible Contato typo (if any)
html_content = html_content.replace("Contatoa", "Contato")
html_content = html_content.replace("Contacto", "Contato")

with open(output_file, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Modification complete.")
