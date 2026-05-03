from pyscript import document
import re

def parse_grades(text):
    clean_text = text.replace(',', '.')
    parts = re.split(r'[\s,]+', clean_text)
    grades = []
    
    for p in parts:
        val = re.sub(r'[^0-9.]', '', p)
        if val.count('.') > 1:
            d = val.split('.')
            val = f"{d[0]}.{''.join(d[1:])}"
        if val:
            try:
                num = float(val)
                if 1.0 <= num <= 6.0:
                    grades.append(num)
            except:
                continue
    return grades

def calc_single(event):
    raw = document.querySelector("#single-input").value
    res = document.querySelector("#results-area")
    g = parse_grades(raw)
    
    if not g:
        res.innerHTML = "<span style='color:#ef4444;'>Wpisz poprawne oceny!</span>"
        return
        
    avg = sum(g) / len(g)
    res.innerHTML = f"<div>Średnia:</div><div class='total-avg'>{avg:.2f}</div>"

def add_row(event):
    list_div = document.querySelector("#subjects-list")
    new_row = document.createElement("div")
    new_row.className = "subject-row"
    new_row.innerHTML = '<input type="text" class="subj-name" placeholder="Przedmiot"> <input type="text" class="subj-grades" placeholder="Oceny: 5 4 3.5">'
    list_div.appendChild(new_row)

def remove_row(event):
    list_div = document.querySelector("#subjects-list")
    if list_div.children.length > 1:
        list_div.removeChild(list_div.lastChild)

def calc_multi(event):
    names = document.querySelectorAll(".subj-name")
    grades_fields = document.querySelectorAll(".subj-grades")
    res_div = document.querySelector("#results-area")
    
    output_html = "<strong>Twoje średnie:</strong><br><br>"
    total_averages = []
    
    for i in range(len(grades_fields)):
        n_val = names[i].value.strip()
        name = n_val if n_val else f"Przedmiot {i+1}"
        g = parse_grades(grades_fields[i].value)
        
        if g:
            s_avg = sum(g) / len(g)
            total_averages.append(s_avg)
            output_html += f"<div style='margin-bottom:8px;'>{name}: <b>{s_avg:.2f}</b></div>"
            
    if not total_averages:
        res_div.innerHTML = "<span style='color:#ef4444;'>Brak ocen!</span>"
        return
        
    final_avg = sum(total_averages) / len(total_averages)
    output_html += f"<div style='margin-top:15px;'>Średnia końcowa:</div><div class='total-avg'>{final_avg:.2f}</div>"
    res_div.innerHTML = output_html