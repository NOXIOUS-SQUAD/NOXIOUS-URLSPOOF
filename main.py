#!/usr/bin/env python3
import os
import sys
import urllib.parse
import urllib.request
import urllib.error

C_RESET = "\033[0m"
C_BLACK = "\033[1;30m"
C_WHITE = "\033[1;37m"
C_GREEN = "\033[1;32m"
C_RED = "\033[1;31m"

# User-Agent para evitar error 403
DEFAULT_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"


def print_banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{C_GREEN}███╗   ██╗ ██████╗ ██╗  ██╗██╗ ██████╗ ██╗   ██╗███████╗    ██╗   ██╗██████╗ ██╗     ███████╗██████╗  ██████╗  ██████╗ ███████╗{C_RESET}")
    print(f"{C_GREEN}████╗  ██║██╔═══██╗╚██╗██╔╝██║██╔═══██╗██║   ██║██╔════╝    ██║   ██║██╔══██╗██║     ██╔════╝██╔══██╗██╔═══██╗██╔═══██╗██╔════╝{C_RESET}")
    print(f"{C_GREEN}██╔██╗ ██║██║   ██║ ╚███╔╝ ██║██║   ██║██║   ██║███████╗    ██║   ██║██████╔╝██║     ███████╗██████╔╝██║   ██║██║   ██║█████╗  {C_RESET}")
    print(f"{C_GREEN}██║╚██╗██║██║   ██║ ██╔██╗ ██║██║   ██║██║   ██║╚════██║    ██║   ██║██╔══██╗██║     ╚════██║██╔═══╝ ██║   ██║██║   ██║██╔══╝  {C_RESET}")
    print(f"{C_GREEN}██║ ╚████║╚██████╔╝██╔╝ ██╗██║╚██████╔╝╚██████╔╝███████║    ╚██████╔╝██║  ██║███████╗███████║██║     ╚██████╔╝╚██████╔╝██║     {C_RESET}")
    print(f"{C_GREEN}╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝ ╚═════╝  ╚═════╝ ╚══════╝     ╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝╚═╝      ╚═════╝  ╚═════╝ ╚═╝{C_RESET}")
    print(f"{C_RED} DISCORD : https://discord.gg/rUwVuu9gbW | DEVELOPER : SCP12 {C_RESET}")
    print('')


def prompt_url():
    print(f"{C_BLACK}┌═════════════════┐")
    print(f"█ {C_WHITE}INGRESE UNA URL {C_BLACK}█")
    print(f"└═════════════════┘")
    url = input(f"{C_GREEN}└═>>> {C_RESET}")
    return url.strip()


def prompt_short_option():
    print(f"{C_BLACK}┌════════════════════════┐")
    print(f"█ {C_WHITE}¿DESEA ACORTAR LA URL? {C_BLACK}█")
    print(f"└════════════════════════┘")
    print(f"{C_BLACK}┃    [ {C_GREEN}01{C_BLACK} ] SI ACORTAR")
    print(f"{C_BLACK}┃    [ {C_GREEN}02{C_BLACK} ] NO ACORTAR")
    opcion = input(f"{C_GREEN}└═>>> {C_RESET}")
    return opcion.strip()


def prompt_restart():
    print(f"{C_BLACK}┌════════════════════════┐")
    print(f"█ {C_WHITE}¿QUÉ DESEA HACER AHORA? {C_BLACK}█")
    print(f"└════════════════════════┘")
    print(f"{C_BLACK}┃    [ {C_GREEN}01{C_BLACK} ] VOLVER AL INICIO")
    print(f"{C_BLACK}┃    [ {C_GREEN}02{C_BLACK} ] SALIR")
    opcion = input(f"{C_GREEN}└═>>> {C_RESET}")
    return opcion.strip()


def shorten_url(url: str) -> str:
    api = 'https://is.gd/create.php?format=simple&url=' + urllib.parse.quote(url, safe='')
 
    req = urllib.request.Request(api)
    req.add_header('User-Agent', DEFAULT_UA)
    req.add_header('Accept', 'text/plain,*/*')
    
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            result = r.read().decode('utf-8', errors='replace').strip()
            if result.startswith('Error'):
                print(f"{C_RED}Error del servidor is.gd: {result}{C_RESET}")
                print(f"{C_RED}Se usará la URL original para generar spoofing.{C_RESET}")
                return url
            return result
    except urllib.error.HTTPError as e:
        print(f"{C_RED}Error HTTP {e.code}: {e.reason}{C_RESET}")
        print(f"{C_RED}Se usará la URL original para generar spoofing.{C_RESET}")
        return url
    except Exception as exc:
        print(f"{C_RED}Error al acortar URL: {exc}{C_RESET}")
        print(f"{C_RED}Se usará la URL original para generar spoofing.{C_RESET}")
        return url


def parse_protocol_and_domain(url: str):
    parsed = urllib.parse.urlparse(url, scheme='http')
    proto = parsed.scheme
    host = parsed.netloc
    if not host:
        parsed = urllib.parse.urlparse('http://' + url)
        proto = parsed.scheme
        host = parsed.netloc
    return proto, host


def normalize_url(url: str) -> str:
    """Normalizar URL - si no tiene esquema, agregar http://"""
    url = url.strip()
    if not url:
        return ''
    parsed = urllib.parse.urlparse(url)
    if not parsed.scheme:
        url = 'http://' + url
    return url


def prompt_words():
    print(f"{C_BLACK}┌══════════════════════════════┐")
    print(f"█ {C_WHITE}INGRESE PALABRAS PARA LA URL {C_BLACK}█")
    print(f"└══════════════════════════════┘")
    words = input(f"{C_GREEN}└═>>> {C_RESET}")
    words = words.strip()
    words = '-'.join(words.split())
    return words


def save_result(original_url: str, spoof_url: str):
    with open('spoofing.txt', 'a', encoding='utf-8') as f:
        f.write(f"{original_url} => {spoof_url}\n")
    print(f"{C_BLACK}\n┌════════════════════════════┐")
    print(f"█ {C_WHITE}URL GUARDADA EN EL ARCHIVO {C_BLACK}█")
    print(f"└════════════════════════════┘")
    print(f"{C_GREEN}└═>>> spoofing.txt{C_RESET}\n")


def build_spoof_url(short_url: str, words: str, is_shortened: bool) -> str:
    """Construir URL spoof a partir de URL acortada o no"""
    parsed = urllib.parse.urlparse(short_url)
    scheme = parsed.scheme or 'https'
    netloc = parsed.netloc or ''
    path = parsed.path.lstrip('/')
    
    if is_shortened and path:
        # Para URLs acortadas: https://words@domain/code
        return f"{scheme}://{words}@{netloc}/{path}"
    elif netloc:
        # Para URLs normales: https://words@domain
        return f"{scheme}://{words}@{netloc}"
    else:
        # Fallback
        return f"{scheme}://{words}@{short_url}"


def main():
    while True:
        print_banner()
        url = prompt_url()
        if not url:
            print(f"{C_RED}No ingresaste una URL válida.{C_RESET}")
            continue

        url = normalize_url(url)
        valor = prompt_short_option()
        protocol, domain = parse_protocol_and_domain(url)

        if valor in ('1', '01'):
            print(f"{C_GREEN}Acortando URL...{C_RESET}")
            shortened = shorten_url(url)
            words = prompt_words()
            spoof = build_spoof_url(shortened, words, is_shortened=True)
            print(f"\n{C_BLACK}┌══════════════┐")
            print(f"█ {C_GREEN}URL SPOOFING {C_BLACK}█")
            print(f"└══════════════┘")
            print(f"{C_BLACK}└═>>> {C_WHITE}{spoof}{C_RESET}\n")
            save_result(url, spoof)
            
        elif valor in ('2', '02'):
            if not domain:
                print(f"{C_RED}No se pudo obtener dominio de la URL.{C_RESET}")
                continue
            words = prompt_words()
            spoof = build_spoof_url(url, words, is_shortened=False)
            print(f"\n{C_BLACK}┌══════════════┐")
            print(f"█ {C_GREEN}URL SPOOFING {C_BLACK}█")
            print(f"└══════════════┘")
            print(f"{C_BLACK}└═>>> {C_WHITE}{spoof}{C_RESET}\n")
            save_result(url, spoof)
        else:
            print(f"\n{C_RED}OPCIÓN INCORRECTA{C_RESET}")
            continue

        # Menú de reinicio o salida
        op = prompt_restart()
        if op in ('1', '01'):
            continue
        elif op in ('2', '02'):
            print(f"{C_GREEN}Saliendo...{C_RESET}\n")
            break
        else:
            print(f"{C_RED}Opción inválida. Saliendo.{C_RESET}\n")
            break


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nSaliendo...')
        sys.exit(0)
