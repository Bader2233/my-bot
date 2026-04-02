import json
import urllib.parse
import requests

URL = "https://gemini.google.com/_/BardChatUi/data/assistant.lamda.BardFrontendService/StreamGenerate"

# ⚠️ Remplace par tes cookies frais si ça expire
COOKIE = """METS_TES_COOKIES_ICI"""

HEADERS = {
    "accept": "*/*",
    "content-type": "application/x-www-form-urlencoded;charset=UTF-8",
    "x-same-domain": "1",
    "cookie": """SOCS=CAISHAgCEhJnd3NfMjAyNTA1MDEtMF9SQzEaAmZyIAEaBgiA6O_ABg; __Secure-BUCKET=CL4B; SEARCH_SAMESITE=CgQI-p8B; S=billing-ui-v3=XCq2t4yRr6oxxPJMiyaVRj-zCTTFMywC:billing-ui-v3-efe=XCq2t4yRr6oxxPJMiyaVRj-zCTTFMywC; SID=g.a0007QjHp1TOt-youpPgtpCiQ9StBZkmDGOsO5syzdly4gYT4KWcSBvHAVKO4BcuuXiBbGKVAAACgYKAZkSARASFQHGX2Mi95fKhTY4pDeuk2j4qn8S8BoVAUF8yKpRByDJ58A6_94y8k1dbGDf0076; __Secure-1PSID=g.a0007QjHp1TOt-youpPgtpCiQ9StBZkmDGOsO5syzdly4gYT4KWcdNglewt_tgihELac3msmEQACgYKARESARASFQHGX2MihpLl9h0Or43JUSTYGpDZIhoVAUF8yKruxwcbGdcBepA4bK5P-MiJ0076; __Secure-3PSID=g.a0007QjHp1TOt-youpPgtpCiQ9StBZkmDGOsO5syzdly4gYT4KWcdFkjaNMA7sNPOijeF79vAwACgYKAeESARASFQHGX2Mi297ARSVEjUGmBhQ_Gkir9BoVAUF8yKpoG4iNwY4PO7ODkGDF2YJ_0076; HSID=ArUZzBpiGCMgqm1pX; SSID=AVZzrChw96dvQfdIm; APISID=zKYRblG7rXBfvC9h/AcQW11scpcJu9acRO; SAPISID=yvDNayfArMdtU-uM/Aq8Tyzw9qEqpyOgxT; __Secure-1PAPISID=yvDNayfArMdtU-uM/Aq8Tyzw9qEqpyOgxT; __Secure-3PAPISID=yvDNayfArMdtU-uM/Aq8Tyzw9qEqpyOgxT; AEC=AaJma5t3xKKeWhIhmpW9dEqtBx24y9IIDUyrAFL5knTfbGZ6UJaWgYU5d08; NID=530=g47IYMRALQwdl9WP6rbp1l593Nxc9mYHGhZLkuuV8F9B7YGfcE0U4n2KE0fPdmt-D95IFRrATgPNvqrhbQV3QUfeyfsJ-LM2CZ8-JsEvZVWoSyaPI2KxuNbtDsXqtJN_al0XH5mEGF23PskJMvoXPr_Ajx2rZ06861OdtQGuWfi2acr9YrAwQ1C2cOIY6C99WXKey0i3M07nQxcViRKZuDpb60Bqlplr97K5M0hJq3TvGjl3g1_XynTkJm5O4QMKDPypPlbHtNbvs8Tm2tmgV2SPWGnNdTgOSig0hsRnToHMCL5KiXgs7x9xr90yRyFI8xdRk3vmKXpW_WQgWeKf7g6c0hANp7ZahFcval2o27R3z20OMq0-LE1-_DpNXbXPrHiaVj2jCFR_b0uri7_RKWBda-cimR-yq3EPvNKGGAbR4agz-QMV1maf5b9usdfAsr_MFtlQK_Pf5Ag8ppqw8vAMXGjM1tR9BJTf-EvVrtYn4-jOso7BFDLH1McYTwec10GaG7EaVYcUHqh3RL5O1ELiwHANuMfkhKMrIU3hEUB2rO18j6PhoIvqba4wMA0bb3daBL-Yv2BCpPtpW-qJx7vMbLLRaEt16FejbmAYvLOqwoxZzGiMrLFbz8A4hXx7ZHcbfn17TVWT8x5csLnfJ1cj-PnrTQrByH96pX5_esOVZt64fKZvq-l0wruniH2L-hAjL4bhmWqHM0GAqr9PZ610es312U67CuUfsSWeIgjH7TVAU1z3VsHDdn3pu1xvkNFp-JYVYfbNdagpwlsNi-KoDjn7pxI2huFvzZcYAlX38F3cNVsiu87TlGejDqQSdHZW4GtK5XK-Div86STksJE-UkXAV73CzxiNKxRitJQBr3ZwDgY4lHEvHyZ5SvZCRk5kTXToRzRRTozmCf5gFdZJunxjyhttaPh6iZMVfAT81sJfng6SKU52GDTKcrtV0lMtzSbABtfDvqRbL6XZe01y_8H8mACUEWgxPizdRrt2GiNrcFlXVydgn49LNhxfgXUVvXFK-vUHVqk8oJ7x2sK4qAVpAslYSIsdfRV0vfl6gqhjupdYvyfl41GA9xm75NTi2k_qo51goO8HC1dAfzrAK482kKNJNe2fEQFTD-0xi90OXH-QVYTZHkmmx0nRFL9mVhoRIijBPXU6Ss2--td2daGHj_QhtMg8PtxxEh-FASovYJ37IwsvwyCUbr-uK2E8UrML_bt2y7TcLXgZA_S9am6f7yccY6zlDohd1IQX_VH8ahgIioCG4uk95laSUHZds3fXMfMrT03fuLOIcIzgdnndC-5zPdpD2qi-XsyLfPbJS0b0DzfNLNi5w2CsLb3eSaVJw__Xj_SXA4wmFca7m5ebmJgZOEA22-o8-_FitnISvSFjD8dXB2dztvtElcIf8IegsR2jQaF_gY0Uc-0ksz-Pr4JSDhkcO9prKuB3qgZDjnaHhFL0-1p-8VD7WqWFwYHcYjRi1VcS1k5zCm9qGePhLpewgvSj26nFONKMavJno1VOyB0Hs4wNJXnR0POpv5FJqjn_NSEKeSgPSS1Oy7aJlMoVtPpgTtsmWtZJ7dZTeCuIwGqwl9nG0Zs2Vi-JS1XKnKqQYpZB0e8hf-PurHqpWQYKrPTvjdX23j-_7uozhbQmazWjT7uo-51_nd6NVwjZEEMLaspSiWKSGxAe5AHqNXCN9ruFK988t8MkS_tuHBsInJuNT0fxqSF4jXmIBruEzcey-hXa_6hHjaFBwTCe56BzGWe196dt9Kb7t2Tqqllxj4XfvydxuDciQ99gduoE81zXNXXvChDqK47wHayzmTVIhoHcXAajDOEjRO4aTY9a6f0VfWBL_9gPpC6BqPHXHAWpYd2LPF5X2z4zApAk6EGNjNjCSAWno8iAJUUYPhwBVgUg7j97yAH9fmogFWhTvfDCdvOS4ZdaPteuIuQzk-JaIQM-G1yl6dD57ilEZsstKaVw8ol6IyEwBcLPktoEcPz_2QA_G-d26ztwqXoYAGWuSuEiRJgoj_hagxywESIRcmd39dHclTpFy0k-oE4oEefu8jCy_Qhd45WXylso123VtDjtbpdEItIMR6rylrP7KPHagHHCGLulWnYs_ZYi1DL8OzCnjYPN8ToH_6JG9pP_myDigjiV1ntKarz-iB8iWr8ZGFKnNHtSKtwsivHzwvyHZ-QbDoNmg91_n9F5FM7ZJ_W-PaLktLApodU41LUIOoua2t_zz0VNvV1FsEL82lDQHIxXLaFFQzOWGq1liKeKKT_8EJnJFfbUwrtAmEmU49u5amfI8xhvp7YQGUHhWRKCGx4n5eN-IId44WZa8xNPicNb63zAy9wfHYVMYTCq5_5lVpVvFG1YQRSf_lRbapw; __Secure-1PSIDTS=sidts-CjIBWhotCe-bMwuSK_5eJD6f5jb6sZrXnbQ7Pn-VkxnrkfTZVWoKdZ-WOKy6j3THt8qAVRAA; __Secure-3PSIDTS=sidts-CjIBWhotCe-bMwuSK_5eJD6f5jb6sZrXnbQ7Pn-VkxnrkfTZVWoKdZ-WOKy6j3THt8qAVRAA; SIDCC=AKEyXzX9sbyeMG79pX7X911qZMT2ILR3Jc0OFMBx47cB0Ji8ZGcMEg0w3nxFIoGDISyMFc9Pyw; __Secure-1PSIDCC=AKEyXzW9xNHWHK-oRgrvDr_XhuVSjQ2QXMAgpV3cOFjxvazUIEFWFNGzsG8T6YnANI1lef2Bano; __Secure-3PSIDCC=AKEyXzUAg3Aq_4mm-M5EEnHDGsyGG62reoHPr4aunfd6pR6dGMWCT_OyU67KnykOzybYmwmwYTr_"""
}


def build_payload(prompt):
    inner = [
        [prompt, 0, None, None, None, None, 0],
        ["en-US"],
        ["", "", "", None, None, None, None, None, None, ""],
        "", "", None, [0], 1, None, None, 1, 0,
        None, None, None, None, None, [[0]], 0
    ]
    outer = [None, json.dumps(inner)]
    return urllib.parse.urlencode({"f.req": json.dumps(outer)}) + "&"


def parse_response(text):
    text = text.replace(")]}'", "")
    best = ""
    for line in text.splitlines():
        if "wrb.fr" not in line:
            continue
        try:
            data = json.loads(line)
        except Exception:
            continue
        entries = []
        if isinstance(data, list):
            if data[0] == "wrb.fr":
                entries = [data]
            else:
                entries = [i for i in data if isinstance(i, list) and i[0] == "wrb.fr"]
        for entry in entries:
            try:
                inner = json.loads(entry[2])
                if isinstance(inner, list) and isinstance(inner[4], list):
                    for c in inner[4]:
                        if isinstance(c, list) and isinstance(c[1], list):
                            txt = "".join([t for t in c[1] if isinstance(t, str)])
                            if len(txt) > len(best):
                                best = txt
            except Exception:
                continue
    return best.strip()


def ask(prompt):
    payload = build_payload(prompt)
    try:
        res = requests.post(URL, headers=HEADERS, data=payload, timeout=30)
    except requests.exceptions.RequestException as e:
        return f"[ERREUR RÉSEAU: {e}]"
    if res.status_code != 200:
        return f"[ERREUR HTTP {res.status_code}]"
    return parse_response(res.text) or "[Pas de réponse]"
