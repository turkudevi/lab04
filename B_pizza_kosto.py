try:
    diametri_str = input("Shkruani diametrin (cm): ")
    diametri = int(diametri_str)

    cmimi_baze_str = input("Shkruani çmimin bazë (Lek): ")
    cmimi_baze = int(cmimi_baze_str)

    cmimi_final = cmimi_baze

    if diametri >= 30:
        cmimi_final = cmimi_baze * 1.1

    print(f"Çmimi final: {int(cmimi_final)} Lek.")

except ValueError:
    print("Ju lutem shkruani vlera numerike të vlefshme.")
