exec(open("s_v5pt.py").read())
del SPEC[83]  # em es a frase está certa ("que usted confirme")
SPEC[4] = {"tira": {6: "'puñalada' é facada; 'alfinetada' não é isso (soa errado)"}}
SPEC[23]["tira"][2] = "frase torta em espanhol ('no la acepto registrar')"
SPEC[91]["tira"][2] = "'recibimiento' soa errado (cobro/recepción)"
