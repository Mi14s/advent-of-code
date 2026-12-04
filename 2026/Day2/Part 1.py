with open("numbers2.txt") as f:
    route = "vroryryvooyvvvgovvvvvvyroyvvgvggrggrvyvrgyovygogygorvgyvgoyvgoyovogvoovvoorogvvgooyyvvovooryoovooyvyyorvoovoogooovygvvvgoroooorgrvogggoyoyrvyggorvryvyyrvvyrrrygvorvrryygggygygyvgyvygygogrgooyvgyvgyrrovoogyggggoovoggogvrvvrrgyyorrogvgyvvvvrogovoygogorryyooryyvyvyyoggvrooyrgvorvorvvvogoovvovgyvrvyyggyvovggrvyrorryyorovogyogooorogoorgrvvoyryryyvoryvvryyyrygyvgvyyrovggvvryvvyvgvygyvyggroygogorovrvovgrvroovvgrvrvyoyggvyroorrvorogyvggvgogvvgyvryvvvyvovoooyyoyggvoryvyvvrvygvvvgrvvvygryyyoyrvoorrryygyyvvryvgovgrorvgyyvogrgyogoyovgvgvrrroggvvvgggvyryvgvygvrgvoooooovovrrvygvyyvrvvvvgovgrvrgovovvvvvryyvygrrygygryyrvvovrorvvvovogrovrggvygvvoyrrvvyovyoyvrvrvovroyyggrgoyrvyvgorvvyvvyvooygvyovoygyrvrgvvorrovrvrvyggryrvovgoogogyoyrvyyovgyrrvogygyygovrrvgvorrvroyoyrvyvroyrogrggvovyvovovgggvrgvvvgyoyovrorvgyygygvvvogygvyrggvvryvryyogvgoryyoggvgvovggyorryyoygvvryorogoyvoyvgvovyvvoogrgvyrgovvyogrvoovgygyryggrggvryryyrvygvrrggrgyyryvggovgvyoroorrrorvvvvvvrvyvgygvgyogoovyvvogoovogvvvroroyoggvorvogvyoogvrvvoovrvggrvroyyvygrovorvvvrgovvygvryovgvovyv"
    counter = 0
    for i in route:
        while True:
            a = f.read(1)
            counter += 1
            if a == i:
                break
    print(counter - 1)
