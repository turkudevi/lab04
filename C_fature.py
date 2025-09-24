try:
    cmimi_str = input("Shkruani çmimin e produktit: ")
    cmimi = float(cmimi_str)

    sasia_str = input("Shkruani sasinë (≥ 0): ")
    sasia = int(sasia_str)

    if sasia < 0:
        print("Sasia nuk mund të jetë negative.")
    else:
        karta_studenti = input("A keni kartë studenti? (po/jo): ").lower()

        nenshuma = cmimi * sasia
        zbritja = 0

        if karta_studenti == 'po':
            zbritja = nenshuma * 0.10

        shuma_pas_zbritjes = nenshuma - zbritja
        tvsh = shuma_pas_zbritjes * 0.15
        totali = shuma_pas_zbritjes

        
        print("\n--- Fatura ---")
        print(f"Nënshuma: {round(nenshuma, 2)} Lek")
        if zbritja > 0:
            print(f"Zbritja (10%): -{round(zbritja, 2)} Lek")
        print(f"TVSH (15% e informuese): {round(tvsh, 2)} Lek")
        print("------------------")
        print(f"Totali për pagesë: {round(totali, 2)} Lek")

except ValueError:
    print("Keni futur një vlerë të pavlefshme. Ju lutem provoni përsëri.")