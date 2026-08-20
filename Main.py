#menu com opçao gado, cavalo, cana

#vai perguntar logo em seguida a quantidade de gado, em seguida ele vai criar um limite pra esse tanto gado e vai perguntar o numero do brinco do gado e se é macho ou femea, assim vai salvar em um vetor para ele poder acessar depois
#vai ser feito um calculo e vai dizer em quanto teve ser criado um piquete para esse numero gado, apos isso ele vai dizer como separar para ter um piquete em crescimento enquanto o outro mantem o gado se alimentando
#calculo de tempo de permanecimento do grupo de gado em cada piquete e tempo de crescimento de grama em cada piquete livre
#criar opçao se o dono avistar uma vaca prenha ou algo do tipo, criar estimativa de posivel data de nascimento do filhote
#fazer uma aba de vacinas para ter controle, ele vai ler o codigo no final e vai aparecer essa aopçao "ver gados que precisam de vacina" mas pra isso ele vai ter q ver a idade do animal mais ou menos e ver quais vacinas tem q ser usadas, por isso tenho q criar outro vetor para armazenar idade do animal, tambem deve mostrar quais animais ja tmaram e quais nao

gado = []
carteira_de_vacina = []
print('Fazenda Automatica')
print('Escolha oque sua fazenda ira abordar')

menu = int(input('1-Administraçao de gado\n' \
'2-Administraçao de cavalos\n' \
'3-Administraçao de plantio de cana\n'))

capacidade_max_de_ua=0
peso_total=0
ua_total=0
tempo_de_ocupacao=3 #criei um tempo unico para meu codigo
total_vacinados=0
total_nao_vacinados=0
match menu: #primeira vez usando match
     

    case 1:
        area_da_fazenda = float(input("Digite o tamanho da fazenda em m² que deseja usar para pastagem: "))
        hectares = area_da_fazenda / 10000

        quantidade_que_deseja_cadastrar = int(input('Quantos animais deseja cadastrar?'))
        for i in range(quantidade_que_deseja_cadastrar):
                animal = {
                "brinco": int(input("Digite o número do brinco: ")), #utilizaçao de dict pela primeira vez (dicionario)
                "sexo": input("Digite o sexo (M/F): "),
                "peso": float(input("Digite o peso: ")),
                "idade": int(input("Digite a idade do animal em meses: ")),
                "Vacinados": False
                } 
                gado.append(animal)
        for animal in gado: #o i se torna o animal que vou percorrer
             peso_total += animal['peso']
        ua_total = peso_total / 450

        tipo_pastagem = int(input('A pastagem seria:\n' \
        '1-Nativa\n' \
        '2-Braquiária sem adubação\n' \
        '3-Pastagem bem manejada e adubada' \
        '4-Sistema intensivo/irrigado'))

        match tipo_pastagem: #definir valor maximo de ua que a propriedade aguenta de acordo com cada tipo de cuidado(valores aproximados)
             
            case 1: 
                  capacidade_max_de_ua = hectares * 0.5
                  tempo_descanso = 60
                  quantidade_de_piquetes = int((tempo_descanso / tempo_de_ocupacao) + 1) #nao entendi muito bem essa equaçao do gpt, mas foi oq ele me explicou, jarvis sendo jarvis
            case 2: 
                  capacidade_max_de_ua = hectares * 1.5
                  tempo_descanso = 30
                  quantidade_de_piquetes = int((tempo_descanso / tempo_de_ocupacao) + 1)
            case 3: 
                  capacidade_max_de_ua = hectares * 2.7
                  tempo_descanso = 25
                  quantidade_de_piquetes = int((tempo_descanso / tempo_de_ocupacao) + 1)
            case 4: 
                  capacidade_max_de_ua = hectares * 3.7
                  tempo_descanso = 15
                  quantidade_de_piquetes = int((tempo_descanso / tempo_de_ocupacao) + 1)
            case _: print('Opçao inválida')
        
        area_de_cada_piquete = area_da_fazenda / quantidade_de_piquetes
        #o valor total da propriedade e o valor total que tenho em rebanho
        if ua_total <= capacidade_max_de_ua:
           print('\n========================================')
           print('       PLANEJAMENTO DA PASTAGEM')
           print('========================================')
           print(f'Área utilizada:          {area_da_fazenda:.2f} m²')
           print(f'Área em hectares:        {hectares:.2f} ha')
           print(f'Capacidade da fazenda:   {capacidade_max_de_ua:.2f} UA')
           print(f'UA do rebanho:            {ua_total:.2f} UA')
           print(f'Tempo de ocupação:        {tempo_de_ocupacao} dias')
           print(f'Tempo de descanso:        {tempo_descanso} dias')
           print(f'Quantidade de piquetes:   {quantidade_de_piquetes}')
           print(f'Área por piquete:         {area_de_cada_piquete:.2f}m²')
           print('========================================')
           ver_vacinacao=int(input('Deseja iniciar a verificaçao de vacinaçao? 1=sim || 2=nao'))
           if ver_vacinacao == 1: #adicionar no futuro uma lista que mostra quais vacinas cada animal ja tomou
                for animal in gado:
                     if animal['idade'] >= 3:
                          print('Clostridiose ')
                          tomou_vacina=int(input('Esse animal ja tomou a vacina? 1=sim || 2=nao'))
                          if tomou_vacina == 1:
                               animal["vacinado"] = True
                               total_vacinados+=1 #jogar dentro do for se eles foram vacinados 1 por 1 e se nao foram tambem
                               carteira_de_vacina.append({'brinco': animal['brinco'], 'vacina': 'Clostridiose'})
                               #criar um novo dict separado que vai pegar apenas o numero do brinco do animal e suas vacinas, tipo uma consulta de carteirinha devacinaçao bolvina
                          else:
                               total_nao_vacinados+=1
                               #colcoar no dict que o animal (brinco informado) nao foi vacinado, ai ele vai poder ver depois quais animais ja foram vacinados e quais nao

                     if animal['sexo'] == 'f' and animal['idade'] >=3 and animal['idade']<=8:
                          print('As femeas com idade entre 3 a 8 meses deve tomar a vacina da Brucelose')
                          tomou_vacina=int(input('Esse animal ja tomou a vacina? 1=sim || 2=nao'))
                          if tomou_vacina == 1:
                               animal["vacinado"] = True
                               total_vacinados+=1
                               carteira_de_vacina.append({'brinco': animal['brinco'], 'vacina': 'Brucelose'})
                               #criar um novo dict separado que vai pegar apenas o numero do brinco do animal e suas vacinas, tipo uma consulta de carteirinha devacinaçao bolvina
                          else:
                               total_nao_vacinados+=1
                               #colcoar no dict que o animal (brinco informado) nao foi vacinado, ai ele vai poder ver depois quais animais ja foram vacinados e quais nao'
                               #colocar opçao de ver todos os animais que o usuario ja tem
        else:
            print('O rebanho está acima da capacidade da propriedade.')


            ver_rebanho = int(input('Deseja ver seu rebanho? 1=sim || 2=nao'))
            if ver_rebanho == 1:
             for animal in gado:
                 print(f'Brinco: {animal["brinco"]}, Sexo: {animal["sexo"]}, Peso: {animal["peso"]} kg, Idade: {animal["idade"]} meses, Vacinado: {animal["Vacinados"]}')
            else:
                print('Obrigado por usar o programa!')
        #entender como vai ser o calculo da distribuiçao de terras para um bom aproveitamento de piquete, vou precisar da area total que ele digitou, a quantidade total de ua do rebanho

        #perguntar se deseja verificar a vacinaçao do gado
        #criar uma variavel de verificacao de vacinas, vou ter q ler a lista e procurar idades a precisam de vacinadas(pesquisar vacinas essencias para calculo)
        #quando ele tiver lendo ele vai falar "esse animal tera que ser vacinado aos x anos" ai ele vai perguntar, deseja vacinar? se sim ele vacina, se nao ele nao vacina
        #ai ele vai somar vacinados e nao vacinados, ai ele vai salvar o numero total de vacinados e o total de nao vacinados, e vai mostrar qual é qual

        #meu projeto fornece uma estimativa de manejo, não uma recomendação agronômica precisa!!
        #todos os calculos e os valores que criei precisam ser tratados como parâmetros aproximados