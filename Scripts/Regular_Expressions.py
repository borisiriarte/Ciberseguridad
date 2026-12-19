#Regular expressino and how to work with them

#1.- basic flow with the "re" module
import re
phone_regex = re.compile(r"\d{3}-\d{3}-\d{4}")
match = phone_regex.search("My phone number is: 415-555-4242 and my backup number is: 212-555-0199")

if match:
    print("Found: ", match.group())

text = "Connection failed from 192.168.1.45 to 10.0.0.8 on port 22."
ip_regex = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

print(ip_regex.findall(text), "-----------------")

#2.- Grouping, alternation, and character classes
# Parenthesis (): you can create groups within a match
# match.group(n) you can extract specific parts
# Pipe | works like a logic "or" to try alternatives
# Character classes: shorcuts  like \d (digit), \D (No digis), \w (word: letters, digits and underscore)
# \W (No word), \s (blank space) and \S (No space)

import re
hero_regex = re.compile(r"(Batman|Tina Fey)")
m1 = hero_regex.search("Tina Fey and Batman")
if m1:
    print(m1.group())

area_regex = re.compile(r"(\d{3})-(\d{3}-\d{4})")
m2 = area_regex.search("Llamar al 415-555-4242")
if m2:
    print("Number: ", m2.group(1,2))
    print("Number: ", m2.group(1))
    print("Number: ", m2.group(2))

import re
linea_log = "2026-12-09 17:10:02 FAILED_LOGIN user=admin ip=203.0.113.77"
log_regex = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) user=(\w+) ip=(\S+)")

m = log_regex.search(linea_log)
if m:
    fecha, evento, usuario, ip = m.groups()
    print(f"[{fecha}] {evento} -> usuario='{usuario}' desde {ip}")

#3.- Quantifiers; greedy vs nongreedy
# ?: = 0 or once
# * = 0 or more times
# + = 1 or more times
# {n}, {n, }, {n,m} exact repetitions, minimums , or within a range

greedy_ha = re.compile(r"(Ha){3,5}")
search_coincidences = greedy_ha.search("HaHaHaHaHa")
if search_coincidences:
    print(search_coincidences.group())

nongreedy_ha = re.compile(r"(Ha){3,5}?")
nongready_group = nongreedy_ha.search("HaHaHaHaHa")
if nongready_group:
    print(nongready_group.group())

import re

print("exercise #1".center(50, "-"))
#First coincidence
coincidence_regex = re.compile(r"\d")
num_group = coincidence_regex.search("Alert in node 7")

if num_group:
    print(num_group.group())

print("exercise #2".center(50, "-"))
#search specific word
spe_word = re.compile(r"\berror\b")
search_word = spe_word.search("There was an error when connecting")

if search_word:
    print(search_word.group())

print("exercise #3".center(50, "-"))
case_none = re.compile(r"\btoken\b")
search_none = case_none.search("Everything works correctly")

if not search_none:
    print("Not found")

print("exercise #4".center(50, "-"))

extract_all_numbers_regex = re.compile(r"\b\d\b")
numbers_group = extract_all_numbers_regex.findall("Open ports: 2, 8, 9 and 4")

print(numbers_group)
print("exercise #5".center(50, "-"))
extract_all_numbers_regex = re.compile(r"\b\d+\b")
numbers_group = extract_all_numbers_regex.findall("Failed attempts: 12, 345, 8")

print(numbers_group)

print("exercise #6".center(50, "-"))
optional_word = re.compile(r"\bcolou?r\b")
optional_search = optional_word.findall("There is a colour named green and another color named blue")

print(optional_search)

print("exercise #7".center(50, "-"))

search_repeated_words_regex = re.compile(r"\bjaa*\b")
found_repeated_words = search_repeated_words_regex.findall("laugh: ja, jaaa, jaaaaa")

print(found_repeated_words)
print("exercise #8".center(50, "-"))

search_repeated_words_regex = re.compile(r"\bjaa+\b")
found_repeated_words = search_repeated_words_regex.findall("laugh: ja, jaaa, jaaaaa")

print(found_repeated_words)

print("exercise #9".center(50, "-"))

exact_four_digits_regex = re.compile(r"\b(\d{4}){1}\b")
found_all_four_digits_numbers = exact_four_digits_regex.findall("Year 2026, PIN 49, code 0071, password 8947")

print(found_all_four_digits_numbers)

print("exercise #10".center(50, "-"))

repetition_range_regex = re.compile(r"\b[a-zA-Z]{3,5}\b")
found_inrange_words = repetition_range_regex.findall("Ok run system alert log")

print(found_inrange_words)

print("exercise #11".center(50, "-"))

http_procotol_regex = re.compile(r"(?i)\b(https|http)")
coincidences_http = http_procotol_regex.findall("El servicio usa HTTPS en producción y HTTP en pruebas")

print(coincidences_http)
print("exercise #12".center(50, "-"))

port_regex = re.compile(r"\bPort:(\d+)\b")
coincidence_port = port_regex.search("Port:8080")

if coincidence_port:
    print(coincidence_port.group(0))
    print(coincidence_port.group(1))

print("exercise #13".center(50, "-"))
group_coin_regex = re.compile(r"\bUser:\s*(\w+)\s*\|\s*Role:\s*(\w+)\b", re.IGNORECASE)
coincidence_groups = group_coin_regex.search("User: ana | Role: admin")

if coincidence_groups:
    print(coincidence_groups.group(0))
    print(coincidence_groups.group(1))
    print(coincidence_groups.group(2))

print("exercise #14".center(50, "-"))
vowels_regex = re.compile(r"[aeiou]")
coincidences_found = vowels_regex.findall("cybersecurity or programming")

print(coincidences_found)
print("exercise #15".center(50, "-"))
numbers_til_five_regex = re.compile(r"[0-5]")
numbers_coin_found = numbers_til_five_regex.findall("levels: 0, 3, 5, 7, 9")

print(numbers_coin_found)
print("exercise #16".center(50, "-"))
word_search_regex = re.compile(r"\w+")
word_search_regex_1 = re.compile(r"\w+\s+")
found_word = word_search_regex.findall("user_1 ok")
found_word_1 = word_search_regex_1.findall("user_1 ok")

print(found_word)
print(found_word_1)
print("exercise #17".center(50, "-"))
no_digits_regex = re.compile(r"\D")
no_words_regex = re.compile(r"\W")
no_digits_found = no_digits_regex.findall("abc_123\n")
no_words_found = no_words_regex.findall("abc_123\n")

print(no_digits_found, no_words_found)

print("exercise #18".center(50, "-"))
#search only validates the first match
search_ip_regex = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
ip_found = search_ip_regex.search("127.0.0.1 123.2.3.50")


if ip_found:
    print(ip_found.group())

print("exercise #19".center(50, "-"))
parentheses_recognition = re.compile(r"\(\d{3}\)")
parentheses_found = parentheses_recognition.search("State: (200) OK")

if parentheses_found:
    print(parentheses_found.group())

print("exercise #20".center(50, "-"))
text_20 = "<tag>uno</tag><tag>dos</tag>"
greedy_coin = re.compile(r"<tag>.*</tag>")
greedy_coin_found = greedy_coin.findall(text_20)
nongreedy_coin = re.compile(r"<tag>.*?</tag>")
nongreedy_coin_found = nongreedy_coin.findall(text_20)

print(greedy_coin_found)
print(nongreedy_coin_found)
print("exercise #21".center(50, "-"))
group_list_regex = re.compile(r'(\w+)=(\d+)')
group_list_found = group_list_regex.findall("timeout=30 retries=3 port=443")
print(group_list_found)
print("exercise #22".center(50, "-"))
ignore_case_regex = re.compile(r"\badmin\b", re.IGNORECASE)
ignore_case_found = ignore_case_regex.match("ADmin")

if ignore_case_found:
    print(ignore_case_found.group())
print("exercise #23".center(50, "-"))
multiline_block_regex = re.compile(r"Inicio:.*Fin", re.DOTALL)
multiline_block_regex_1 = re.compile(r"Inicio:\s*(.*?)\s*Fin", re.DOTALL)
multiline_block_found = multiline_block_regex.search("Inicio:\nlinea 1\nlinea 2\nFin")
multiline_block_found_1 = multiline_block_regex_1.search("Inicio:\nlinea 1\nlinea 2\nFin")


if multiline_block_found:
    print(multiline_block_found.group())
if multiline_block_found_1:
    print(multiline_block_found_1.group(1))
print("exercise #24".center(50, "-"))
password_sub_regex = re.compile(r"\b\d{4}\b")
hidden_password = re.sub(password_sub_regex, r"****", "PIN 4821 usado y 9012 bloqueado")

print(hidden_password)

print("exercise #25".center(50, "-"))
legible_date_regex = re.compile(r"""
    \b      #Inicio Seccion
    \d{4}-   #Año
    \d{2}-   #Mes
    \d{2}    #Día
    \b      #Final Seccion
""", re.VERBOSE)

legible_date_match = legible_date_regex.search("2026-12-10")

if legible_date_match:
    print(legible_date_match.group())
print("exercise #26".center(50, "-"))
optional_param_regex = re.compile(r"\b(\d{3}-)?\d{3}-\d{4}\b")
optional_param_match = optional_param_regex.search("415-555-4242")
optional_param_match_1 = optional_param_regex.search("555-4242")


if optional_param_match:
    print(optional_param_match.group())
if optional_param_match_1:
    print(optional_param_match_1.group())
print("exercise #27".center(50, "-"))
email_pattern_regex = re.compile(r"\b\w+@\w+\.\w+\b")
email_pattern_match = email_pattern_regex.search("soporte@empresa.com")
email_pattern_match_1 = email_pattern_regex.search("alerta_01@seguridad.org")

if email_pattern_match:
    print(email_pattern_match.group())
if email_pattern_match_1:
    print(email_pattern_match_1.group())
print("exercise #28".center(50, "-"))
formatted_separators_regex = re.compile(r"\b\d{2}[-/.]\d{2}[-/.]\d{4}\b")
formatted_separators_match = formatted_separators_regex.findall("Fechas válidas: 16/12/2026, 05-01-2025 y 28.02.2024. Inválida: 2026-12-16.")
print(formatted_separators_match)

print("exercise #29".center(50, "-"))
severity_tag_regex = re.compile(r"\[([^\]]+)\]")
severity_tag_match = severity_tag_regex.findall("2026-12-10 [WARN] Disco al 85% - [ERR] Timeout")

print(severity_tag_match)
print("exercise #30".center(50, "-"))
pair_ignoring_space_regex = re.compile(r"\b(:?\w+)\s+:\s+(\w+)\b")
pair_ignoring_space_match =pair_ignoring_space_regex.search("clave   :   valor_secreto")

if pair_ignoring_space_match:
    print(pair_ignoring_space_match.group(1))
    print(pair_ignoring_space_match.group(2))

print("exercise #31".center(50, "-"))
comma_every_three_regex = re.compile(r"^\d{1,3}(?:,\d{3})*$")
comma_every_three_match = comma_every_three_regex.search("42,234")

if comma_every_three_match:
    print(comma_every_three_match.group())

print("exercise #32".center(50, "-"))
octect = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]d|\d)"
IPv4_octets_regex = re.compile(rf"^(?:{octect}\.){{3}}{octect}$")

IPv4_octets_match = IPv4_octets_regex.search("192.168.1.1")

if IPv4_octets_match:
    print(IPv4_octets_match.group())

print("exercise #33".center(50, "-"))
ip = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]\d|\d)"
date = r"\[([^\]]+)\]"
parse_regex = re.compile(rf"^((?:{ip}\.){{3}}{ip})\s-\s(\w+)\s{date}\s\"([A-Z]+)\s(/\S+)\sHTTP/1\.1\"\s(\d{{3}})")
parse_match = parse_regex.search('10.0.0.5 - admin [10/Dec/2026:18:55:00] "GET /login HTTP/1.1" 401')

if parse_match:
    print(parse_match.groups())

print("exercise #34".center(50, "-"))
texto = r'msg="Dijo \"hola\" y salió" next="ok"'
patron = r'"((?:\\.|[^"\\])*)"'

resultados = re.findall(patron, texto)
print(resultados)
print("exercise #35".center(50, "-"))

destruct_URL_regex = re.compile(r"(https?)://(\w+(\.\b\w{3}\b)?)(?::(\d{1,5}))?(/[^\s\]]*)")
destruct_URL_match = destruct_URL_regex.search("[https://ejemplo.org:8443/api/v1/status]")

if destruct_URL_match:
    print(destruct_URL_match.groups())

print("exercise #36".center(50, "-"))
find_protocol_three_regex = re.compile(r"\b[A-Z]{3}\b")
find_protocol_three_matches = find_protocol_three_regex.findall("En el servidor hay SSH, HTTPS, RDP y FTPS")
print(find_protocol_three_matches)
# --------------------------------------------
print("exercise #37".center(50, "-"))
strict_password_regex = re.compile(r"^(?=.*[A-Z])(?=.*\d).{8,}$")
strict_password_match = strict_password_regex.search("clave123")
strict_password_match_1 = strict_password_regex.search("clAve123")
print(bool(strict_password_match))
print(bool(strict_password_match_1))
# --------------------------------------------
print("exercise #38".center(50, "-"))
credit_card_number_regex = re.compile(r"\b(?:\d{4}-){3}(?P<last_four>\d{4})\b")
credit_card_number_match = credit_card_number_regex.search("Tarjeta: 4532-8910-2234-9981")

if credit_card_number_match:
    print(credit_card_number_match.group("last_four"))

hidden_number_credit_card = credit_card_number_regex.sub(r"XXXX-XXXX-XXXX-\g<last_four>", "Tarjeta: 4532-8910-2234-9981")

print(hidden_number_credit_card)
# --------------------------------------------
print("exercise #39".center(50, "-"))
duplicate_regex = re.compile(r"\b(\w+)\s+\1\b", re.I)
duplicate_matches = duplicate_regex.findall("El el sistema detectó un un error crítico")

print(duplicate_matches)
# --------------------------------------------
print("exercise #40".center(50, "-"))
text ="""
HOST: web-01
IP: 192.168.1.10
STATUS: UP

HOST: db-02
IP: 192.168.1.20
STATUS: DOWN"""
multiline_block_param_regex = re.compile(r"([A-Z]+:\s[\w.-]+)")
multiline_block_param_match = multiline_block_param_regex.findall(text)

pattern = re.compile(r"""
    HOST:\s*(?P<host>[\w.-]+\r?\n)
    IP:\s*(?P<ip>(?:\d{1,3}\.){3}\d{1,3})\r?\n
    STATUS:\s*(?P<status>[A-Z]+)
""", re.VERBOSE)


print(multiline_block_param_match)

print(pattern.findall(text))