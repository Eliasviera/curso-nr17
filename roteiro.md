# Curso NR-17 · Ergonomia e Riscos Psicossociais — Roteiro narrado

**Versão:** 2.0 · **Base:** NR-17 (Portaria SEPRT nº 8.873/2021, vigente desde 03/10/2022, consolidada pela Portaria MTP nº 4.219/2022) e NR-01 cap. 1.5 (Portaria MTE nº 1.419/2024, vigência 26/05/2026)
**Carga:** 4 h de certificado — **1h21 de teoria narrada** (190 telas, 81:29 medidos no áudio gerado) + **2h46 de prática em campo** (presencial, módulo 7) = 4h07 de conteúdo
**Estado deste arquivo:** roteiro completo e narrado — abertura e módulos 1 a 8, 190 telas, 1h21 de narração (81:29 de áudio em `audio/`), 41 questões de módulo. Tempos do cabeçalho = duração real do mp3.
**Formato:** 16:9, 1920×1080, 25 fps · voz sintetizada pt-BR · legenda embutida · janela de LIBRAS
**Convenção de tela:** `N.N` · duração · narração · imagem (prompt de IA) · animação · texto na tela · acessibilidade

---

## 0. Regras de produção

**Voz e léxico TTS** — 135 palavras/min, com as pausas medidas no áudio: 300 ms na vírgula (respiro curto), 450 ms em dois pontos, ponto e vírgula e travessão, 550 ms no ponto (pausa normal do português). O gerador sintetiza trecho a trecho e insere esses silêncios; a pontuação fica no fim do trecho para a entonação sair certa. NR-17 lê-se "ene erre dezessete"; NR-01 "ene erre zero um"; AEP "a e pê"; AET "a e tê"; GRO "gê erre ô"; PGR "pê gê erre"; LER "ler"; DORT "dorte"; SESMT "sésmite"; checklist "cheque liste"; meta "méta" (E aberto); CIPA "cipa"; cm "centímetros"; kg "quilos".

**Imagem** — mesmo estilo do curso NR-01: vetorial semi-realista, paleta institucional (verde `#1F4D3A`, areia `#F5F1E8`, alerta `#C2410C`), elenco fixo de 6 personagens, nenhum texto dentro da imagem.

**Animação** — sempre o par errado → certo; destaque por contorno vetorial, sem exibir dor, lesão ou sangue.

**Cena** — a linha `**Cena:** <movimento> · texto em M:SS` é obrigatória nas 86 telas. O movimento (`aproxima`, `afasta`, `direita`, `esquerda`) roda em keyframe linear com duração igual à narração medida da tela; o `texto em` é o instante em que o painel de texto entra, contado do início do áudio. Padrão adotado: 45 % da duração (arredondado), recuado quando a animação dos itens passaria do fim; mínimo 6 s, máximo 35 s. Para mudar uma tela, edite só a linha dela e rode `python build.py`.

**Acessibilidade** — legenda embutida + `.vtt`, transcrição em PDF, LIBRAS, contraste AA, nenhuma informação só por cor.

**Regra editorial** — o curso ensina princípio e comportamento, não prescreve medida de posto: a medida sai da AEP/AET feita por profissional habilitado. Dito em tela.

---

# ABERTURA — O olhar de quem é da área

## Tela 0.1 — Abertura · parte 1: do escritório para a produção · 0:31
**Narração (voz):**
"Falando dos riscos de ergonomia no ambiente de trabalho, a gente vê que muita gente foca só na parte burocrática, de escritório: a mesa, o apoio de pulso, o mouse. Mas quem é da segurança do trabalho olha também para as condições reais da atividade — e elas aparecem em qualquer setor: em todo tipo de indústria, de alimento a química, na energia elétrica, no petróleo e gás, no biodiesel e no etanol, na construção civil, no armazém, no transporte, na lavoura."

**Imagem (IA):** cena dividida ao meio por luz: à esquerda, estação de escritório com monitor e apoio de pulso; à direita, três faixas empilhadas — galpão industrial com soldador inclinado sobre a bancada, lavoura com trabalhador curvado colhendo hortaliças e subestação elétrica com transformadores e torres de transmissão. Sem texto.
**Animação:** a metade do escritório escurece e as três faixas da produção ganham foco, uma após a outra.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "Ergonomia não é só mesa e cadeira."
**Acessibilidade:** legenda + descrição da cena em áudio.

## Tela 0.2 — Abertura · parte 2: onde o corpo sofre · 0:22
**Narração (voz):**
"É aquela pessoa que pega um peso desproporcional. É aquela que se posiciona num determinado local para fazer a atividade e fica ali o tempo todo, naquela demora que também vai deixando a pessoa tensa. É o soldador se retorcendo todinho para fazer uma solda. É quem descarrega o caminhão sozinho, na pressa da janela de entrega. É a escada com o degrau muito fino, com a pessoa em cima, equilibrando o corpo."

**Imagem (IA):** galpão industrial com quatro situações no mesmo enquadramento: trabalhador erguendo caixa pesada, operador parado no posto, soldador de perfil com o tronco torcido e pessoa equilibrando-se numa escada de degrau fino. Sem texto.
**Animação:** um contorno vetorial acompanha cada uma das quatro situações em sequência, incluindo a curvatura do tronco do soldador.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Peso, demora, torção, equilíbrio."
**Acessibilidade:** legenda + as quatro situações descritas em texto.

## Tela 0.3 — Abertura · parte 3: o que o curso faz · 0:28
**Narração (voz):**
"Então o assunto é muito mais amplo do que parece, quando a gente entende a necessidade de fazer uma avaliação de risco que leve a ergonomia em conta. E é isso que este curso faz: tira a ergonomia do escritório e leva ela para o lugar onde o corpo realmente sofre — a sua obra, a sua planta, a sua usina, a sua plataforma, a sua subestação, a sua lavoura, o seu posto. O setor muda o cenário, não o método."

**Imagem (IA):** mosaico de quatro recortes: canteiro de obra com guindaste e dois trabalhadores de capacete, usina com silos e vapor ao fim da tarde, subestação elétrica com transformadores e torres de transmissão, e lavoura em fileiras com trabalhador colhendo. Sem texto.
**Animação:** a câmera vetorial percorre os quatro recortes, um a um, do canteiro à lavoura.
**Cena:** afasta · texto em 0:11
**Texto na tela:** "A sua obra, a sua linha, o seu posto."
**Acessibilidade:** legenda + frase final em texto.

## Tela 0.4 — O que você leva deste curso · 0:59
**Narração (voz):**
"Ao longo da etapa teórica, você vai passar por oito blocos. Primeiro, o que a norma dezessete exige e o que mudou. Depois, os riscos de ergonomia na prática: peso, postura, repetição e ritmo. Em seguida, o que quase ninguém olha: carga mental, pressão por meta, falta de pausa e falta de autonomia. O quarto bloco é o foco novo da legislação: riscos psicossociais e saúde mental, que entram no gerenciamento de riscos em maio de dois mil e vinte e seis. Depois vêm a avaliação preliminar de ergonomia, a AEP, e as medidas de controle. O sétimo bloco leva a avaliação ao teletrabalho, ao híbrido e ao remoto, que a norma também alcança. E fechamos com a prática em campo. Ao final de cada bloco há questões com explicação; no encerramento, a avaliação final emite o certificado."

**Imagem (IA):** sete cartões/módulos em perspectiva sobre bancada, cada um com um ícone-objeto (prancheta, caixa, cronômetro, cabeça com engrenagem, checklist, escada, capacete).
**Animação:** os sete cartões se acendem em sequência conforme a narração.
**Cena:** direita · texto em 0:24
**Texto na tela:** "8 blocos · 1h21 de teoria + 2h46 de prática · certificado de 4 h"
**Acessibilidade:** lista dos oito blocos em texto lateral.

---

# MÓDULO 1 — Introdução à NR-17
**Base:** NR-17, itens 17.1, 17.2, 17.3.1, 17.3.8 e 17.4; NR-01 cap. 1.5 (Portaria MTE nº 1.419/2024)
**Objetivo:** ao final, o trabalhador sabe o que a NR-17 exige, entende que ergonomia inclui organização do trabalho e fatores psicossociais, e conhece a responsabilidade da empresa e a sua.
**Carga:** 4:58 · 9 telas · quiz de 5 questões

## Tela 1.1 — Parte 1: o que a norma pede · 0:36
**Narração (voz):**
"A norma dezessete é de mil novecentos e setenta e oito e foi reescrita em dois mil e vinte e um, valendo desde outubro de dois mil e vinte e dois. O que ela pede é direto: a empresa tem que avaliar as situações de trabalho que exigem adaptação às características do trabalhador, e implementar as medidas de prevenção necessárias. Essa primeira avaliação se chama avaliação preliminar de ergonomia, a AEP. Ela pode ser feita por abordagem qualitativa, semiquantitativa ou quantitativa — depende do risco e do que a lei exige."

**Imagem (IA):** técnica de segurança com prancheta de folha em branco ao lado de operadora em posto de montagem; ao fundo, quadro na parede só com formas coloridas — nenhuma letra, número ou rótulo.
**Animação:** a prancheta recebe o marcador da AEP; o contorno da bancada mostra o que será avaliado.
**Cena:** afasta · texto em 0:15
**Texto na tela:** "AEP: a primeira avaliação, com o posto em operação."
**Acessibilidade:** a definição de AEP e as três abordagens em texto.

## Tela 1.2 — Parte 2: da AEP ao plano de ação · 0:31
**Narração (voz):**
"O resultado não fica na gaveta: os resultados entram no inventário de riscos e as medidas viram plano de ação, nos termos do PGR, com responsável e prazo. E a AEP não é o fim: a norma obriga a análise de ergonomia do trabalho, a AET, em quatro situações. A primeira: quando se observa a necessidade de uma avaliação mais aprofundada. A segunda: quando as ações adotadas se mostram inadequadas ou insuficientes."

**Imagem (IA):** galpão: técnica de segurança, encarregado e operador em volta da bancada com pranchetas e planta baixa simples; ao fundo, mural com cartões coloridos.
**Animação:** as fichas migram da prancheta para o quadro; a seta liga inventário, plano de ação e AET.
**Cena:** aproxima · texto em 0:14
**Texto na tela:** "AEP → inventário de riscos → plano de ação com responsável e prazo"
**Acessibilidade:** o fluxo em três etapas e as duas primeiras situações de AET em texto.

## Tela 1.3 — Parte 3: a AET e a escuta · 0:31
**Narração (voz):**
"A análise também é obrigatória quando o acompanhamento de saúde sugere, nos termos do PCMSO, e quando a análise de acidente ou de doença relacionada ao trabalho indica causa nas condições de trabalho, nos termos do PGR. O relatório da AET fica guardado por vinte anos. Tem um ponto que muita empresa esquece e a norma escreve com todas as letras: os empregados precisam ser ouvidos na AEP e na AET. Não é favor, é requisito."

**Imagem (IA):** técnico de segurança sentado à mesa com uma trabalhadora, ouvindo e anotando em folha em branco; pasta fechada sobre a mesa e prateleira de caixas de arquivo ao fundo; galpão desfocado atrás.
**Animação:** a caneta percorre a folha enquanto a trabalhadora fala; a pasta se fecha ao final.
**Cena:** afasta · texto em 0:14
**Texto na tela:** "AET em 4 situações · relatório guardado 20 anos · trabalhador ouvido"
**Acessibilidade:** as duas últimas situações, o prazo de guarda e a exigência de escuta em texto.

## Tela 1.4 — Ergonomia não é mesa e cadeira · 0:52
**Narração (voz):**
"Quando se fala em ergonomia, quase todo mundo pensa em cadeira, monitor e apoio de pulso. Isso é ergonomia, mas é a parte pequena. A norma trata de mobiliário, sim, e trata também de transporte de carga, de levantamento de peso, de postura, de repetição, de ritmo, de conteúdo da tarefa e de condições ambientais como luz, ruído e temperatura. Ou seja: ergonomia é adaptar o trabalho ao corpo de quem trabalha. Se a peça está longe, se a bancada está baixa, se a caixa pesa mais do que o procedimento permite, se a meta subiu sem subir o efetivo — tudo isso é ergonomia. E tudo isso adoece. O corpo não separa o que é físico do que é da organização: ele sente o conjunto."

**Imagem (IA):** painel com quatro recortes — escritório (monitores só com manchas de cor, sem interface nem texto), canteiro com trabalhador carregando bloco, linha de montagem sem placas e cabine de empilhadeira sem marca. Nenhum texto legível.
**Animação:** os quatro recortes entram em sequência e recebem o mesmo contorno vetorial.
**Cena:** esquerda · texto em 0:22
**Texto na tela:** "Adaptar o trabalho ao corpo — em todo lugar."
**Acessibilidade:** os quatro domínios nomeados em texto.

## Tela 1.5 — Parte 1: os seis fatores da organização do trabalho · 0:23
**Narração (voz):**
"O item dezessete ponto quatro da norma lista o que conta como organização do trabalho: as normas de produção, o modo operatório quando aplicável, a exigência de tempo, o ritmo de trabalho, o conteúdo das tarefas e os instrumentos e meios técnicos disponíveis, e os aspectos cognitivos que possam comprometer a segurança e a saúde do trabalhador."

**Imagem (IA):** célula de produção num só enquadramento com os seis fatores visíveis: supervisora com prancheta (normas), operador com as mãos na peça (modo operatório), relógio grande na parede (tempo), esteira ao fundo (ritmo), pilha de peças iguais (conteúdo) e trabalhador parado com a mão na testa (cognitivo).
**Animação:** um contorno vetorial percorre os seis elementos na ordem da narração.
**Cena:** aproxima · texto em 0:10
**Texto na tela:** "Normas · modo operatório · tempo · ritmo · conteúdo · cognitivo"
**Acessibilidade:** os seis fatores em lista de texto.

## Tela 1.6 — Parte 2: o que isso quer dizer na prática · 0:21
**Narração (voz):**
"Traduzindo: a norma entra na forma como o serviço é organizado, não só no equipamento. Se o ritmo é imposto pela esteira, se o cronômetro manda, se a pessoa só aperta um botão o dia inteiro, se o caminhão tem que sair no horário e a conferência é feita correndo, se a ordem vem de dois chefes diferentes e ela não sabe qual seguir — isso é risco ergonômico previsto em norma."

**Imagem (IA):** galpão industrial: técnico de segurança, encarregado e dois operadores de uniforme em volta de bancada metálica com documento aberto; máquinas ao fundo.
**Animação:** as etiquetas acendem uma a uma sobre a esteira, o relógio e os dois supervisores.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Esteira, cronômetro, botão único, dois chefes: risco previsto em norma."
**Acessibilidade:** os quatro exemplos da cena nomeados em texto.

## Tela 1.7 — Parte 3: o que mudou com a NR-01 · 0:15
**Narração (voz):**
"E desde a atualização da NR-01, em dois mil e vinte e quatro, com vigência em maio de dois mil e vinte e seis, os fatores de risco psicossociais entram expressamente no gerenciamento de riscos, com a AEP como via de identificação."

**Imagem (IA):** técnica de segurança apresentando um painel de gerenciamento de riscos a um pequeno grupo de trabalhadores no galpão; uma trabalhadora ao lado, com expressão de cansaço; sem texto legível.
**Animação:** o painel se completa com um marcador novo, destacado dos demais.
**Cena:** esquerda · texto em 0:06
**Texto na tela:** "Desde 26/05/2026: psicossociais no gerenciamento de riscos."
**Acessibilidade:** a data de vigência e a via de identificação (AEP) em texto.

## Tela 1.8 — A responsabilidade da empresa · 0:42
**Narração (voz):**
"A responsabilidade é da empresa e não se transfere para o trabalhador. É a empresa que identifica o perigo, avalia o risco, define a medida de prevenção, dá prazo e verifica se funcionou. É ela que mantém a AEP e o inventário de riscos atualizados, que registra o plano de ação e que comunica aos trabalhadores os riscos e as medidas previstas. E é ela que responde quando o posto adoece alguém. Treinar a pessoa para levantar peso com a coluna reta é útil, mas não substitui uma bancada na altura certa ou um carrinho que já existe no almoxarifado e ninguém usa. Medida de comportamento é a última da fila — nunca a primeira."

**Imagem (IA):** técnica de segurança apontando o quadro do plano de ação, que traz só quatro cartões coloridos e nenhum texto; gestor ao lado dela; operadora de uniforme cinza e touca observando; carrinho vazio junto à bancada.
**Animação:** a hierarquia das medidas aparece como quatro degraus vetoriais (eliminar, mecânico, ajustar posto, comportamento).
**Cena:** direita · texto em 0:19
**Texto na tela:** "Quem responde pelo posto é a empresa."
**Acessibilidade:** a hierarquia em quatro linhas de texto.

## Tela 1.9 — O que é seu, o que é da empresa · 0:47
**Narração (voz):**
"Então o que é seu? Três coisas, e nenhuma delas é 'aguentar calado'. Primeira: participar. Quando a avaliação passar no seu posto, diga o que incomoda, mostre a tarefa que dói, mostre o gesto que você repete o turno inteiro. Segunda: usar o que existe — carrinho, talha, apoio, pausa, revezamento. Terceira: relatar. Dor que repete, formigamento, perda de força, insônia por causa do turno: isso se comunica, e de preferência por escrito. A norma garante que você seja ouvido; o resto é obrigação da empresa. E lembre: relatar cedo é o que mantém o problema pequeno."

**Imagem (IA):** operadora conversando com a técnica de segurança no próprio posto, apontando a bancada; tablet com tela em branco; crachá liso, sem nome, foto ou rabisco; nenhum texto legível.
**Animação:** três ícones vetoriais aparecem um a um (participar, usar, relatar); cartela final com os canais de relato em overlay.
**Cena:** afasta · texto em 0:20
**Texto na tela:** "Participar · Usar · Relatar"
**Acessibilidade:** os três deveres e os canais em texto na cartela final.

### Quiz do Módulo 1

**1. A Avaliação Ergonômica Preliminar (AEP), segundo a NR-17, deve ser realizada:**
a) Só quando o trabalhador se acidenta · b) Antes e durante a operação do posto, e revista quando a tarefa, o ritmo ou o ambiente mudam · c) Apenas em postos de escritório · d) Somente por exigência do sindicato
**Correta:** b
*Feedback:* "A AEP antecede e acompanha a operação. Mudou a tarefa, a máquina, a meta ou o layout? A avaliação volta."

**2. A norma determina, sobre ouvir os trabalhadores na avaliação ergonômica:**
a) Que é opcional, a critério do supervisor · b) Que só vale para o SESMT · c) Que os empregados devem ser ouvidos na AEP e na AET · d) Que basta a opinião do gerente da área
**Correta:** c
*Feedback:* "O item 17.3.8 é literal: os empregados devem ser ouvidos. Quem passa o turno no posto conhece a dificuldade que nenhum formulário captura."

**3. Ritmo imposto pela máquina, cronômetro na tarefa e meta que sobe sem mudar o efetivo são:**
a) Assunto de motivação da equipe · b) Fatores de organização do trabalho previstos na NR-17 · c) Fora do escopo da ergonomia · d) Só relevantes se houver afastamento médico
**Correta:** b
*Feedback:* "O item 17.4 lista exigência de tempo, ritmo e conteúdo da tarefa. É risco de ergonomia previsto em norma, não questão de perfil."

**4. Sobre os fatores de risco psicossociais, é correto afirmar:**
a) Não têm previsão normativa no Brasil · b) Foram incluídos expressamente no gerenciamento de riscos pela Portaria MTE nº 1.419/2024, com a AEP da NR-17 como via de identificação · c) Dependem apenas do perfil psicológico do trabalhador · d) Só se aplicam a empresas com mais de mil empregados
**Correta:** b
*Feedback:* "Desde 26/05/2026 os psicossociais integram o GRO. Identificar perigo, avaliar risco, definir medida e acompanhar: o mesmo ciclo dos outros riscos."

**5. Quando a medida de controle é 'treinar o trabalhador para levantar peso com a coluna reta', ela:**
a) Substitui a correção da bancada · b) É a primeira medida a ser adotada · c) É útil, mas vem depois de eliminar o esforço, usar recurso mecânico e ajustar o posto · d) Dispensa a AEP
**Correta:** c
*Feedback:* "Comportamento é a última camada da hierarquia de controle. Carrinho parado no almoxarifado não corrige nada."

---

---

# MÓDULO 2 — Riscos ergonômicos físicos, na prática
**Base:** NR-17, itens 17.4.2 e 17.4.3 (medidas de prevenção da sobrecarga), 17.5.1 a 17.5.6 (levantamento, transporte e descarga de materiais) e Anexo I
**Objetivo:** ao final, o trabalhador reconhece o risco físico no próprio posto — peso, postura mantida, postura forçada, repetição, força e vibração — e sabe qual medida pedir.
**Carga:** 14:27 · 32 telas · quiz de 6 questões

## Tela 2.1 — Parte 1: o mito do peso isolado · 0:25
**Narração (voz):**
"Peso desproporcional é o risco que mais aparece na produção e o que mais gente acha que resolve com 'levanta com a perna'. Só que o peso, sozinho, conta pouco. A mesma caixa de vinte quilos é um problema pequeno se você pega junto ao corpo, na altura da cintura, e um problema grande se você pega no chão, com os braços esticados, e ainda gira o tronco."

**Imagem (IA):** três trabalhadores na mesma oficina, todos com a mesma caixa de papelão: um pega no chão com os braços esticados e o tronco torcido, outro segura longe do corpo com a coluna arqueada, e o terceiro mantém a caixa junto à barriga, na altura da cintura, com os joelhos dobrados e a coluna reta; carrinho de plataforma vazio ao lado.
**Animação:** as três cenas aparecem em sequência; as duas primeiras recebem X e a terceira recebe verificação.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "O peso, sozinho, conta pouco."
**Acessibilidade:** as três formas de pegar descritas em texto; nenhuma informação só por cor.

## Tela 2.2 — Parte 2: os cinco fatores de avaliação · 0:19
**Narração (voz):**
"Então a conta tem cinco parcelas: o peso, a distância entre a carga e o seu corpo, a altura de onde ela sai e para onde ela vai, a frequência com que você faz isso na hora, e a qualidade da pega — se cabe a mão inteira, se tem alça, se o piso está limpo."

**Imagem (IA):** trabalhador segurando a caixa junto ao corpo, com trena amarela esticada entre a carga e o tronco; a mesma caixa aparece também no piso e numa prateleira acima do ombro, com relógio de parede ao fundo e as mãos enluvadas na alça da caixa.
**Animação:** cada um dos cinco fatores ganha um marcador numerado, um por vez: peso, distância, altura, frequência e pega.
**Cena:** direita · texto em 0:08
**Texto na tela:** "Peso · distância · altura · frequência · pega"
**Acessibilidade:** os cinco fatores em lista de texto, cada um com ícone distinto.

## Tela 2.3 — Parte 3: o que diz a norma e como agir · 0:31
**Narração (voz):**
"O Anexo um da norma trata disso: ele avalia a atividade de transporte manual, não o objeto. E o item dezessete ponto cinco ponto dois ponto um veda o levantamento não eventual quando a pega fica a mais de sessenta centímetros do corpo. E o limite que vale no seu turno está no procedimento da empresa e na avaliação do posto — não é para descobrir no meio do serviço. Se a carga passa do que está previsto, ela espera a talha, o carrinho ou a segunda pessoa."

**Imagem (IA):** trabalhador de pé ao lado de um caixote pesado no piso, com a mão erguida em sinal de parada; ao fundo a talha com cinta pendurada, o carrinho de plataforma e um colega se aproximando para ajudar; na bancada lateral, prancheta e folha de procedimento sem texto legível.
**Animação:** a cota dos sessenta centímetros aparece entre a carga e o corpo; em seguida entram a talha, o carrinho e a segunda pessoa.
**Cena:** afasta · texto em 0:14
**Texto na tela:** "A norma avalia a atividade, não o objeto."
**Acessibilidade:** a cota e a vedação descritas em texto; legenda embutida.

## Tela 2.4 — Caso 1 · parte 1: o soldador que se retorce · 0:35
**Narração (voz):**
"Vou te mostrar um caso que aparece em quase todo tipo de indústria e em quase toda obra — metalúrgica, frigorífico, refinaria, canteiro —, e que se repete em montagem, em manutenção e em armazém. O soldador precisa soldar uma peça que está apoiada num cavalete, na altura errada, e a junta está no lado de baixo. Para enxergar a poça de solda, ele se retorce todinho: torce o tronco, estica o pescoço, levanta um ombro, apoia o peso numa perna só. E fica assim por minutos, com o eletrodo na mão, o braço suspenso e o corpo em compensação."

**Imagem (IA):** soldador de perfil com máscara de solda, tronco torcido e pescoço em extensão, soldando a junta na parte de baixo de uma peça apoiada num cavalete baixo, com o peso do corpo sobre uma perna só; oficina de caldeiraria com luz de janela alta.
**Animação:** contorno vetorial acompanha a curvatura do tronco e o ombro levantado, marcando cada compensação.
**Cena:** aproxima · texto em 0:14
**Texto na tela:** "O posto é que está torto."
**Acessibilidade:** legenda destacada; a compensação postural descrita em texto.

## Tela 2.5 — Caso 1 · parte 2: o erro não é do soldador · 0:17
**Narração (voz):**
"Repara no que aconteceu: não é o soldador que está com postura errada. É o posto que está errado, e o corpo dele está pagando a conta. A lesão que vem disso não é uma queda, é acúmulo: ombro, lombar, pescoço, punho."

**Imagem (IA):** o mesmo cavalete baixo com a peça de aço e a junta na face inferior, visto de perto, e o soldador ao lado com a máscara levantada, olhando o próprio posto; ao fundo, outros dois postos de solda com cavaletes em alturas diferentes.
**Animação:** a peça e o cavalete recebem contorno vetorial, enquanto o contorno do soldador fica estático.
**Cena:** afasta · texto em 0:08
**Texto na tela:** "A lesão não é queda: é acúmulo."
**Acessibilidade:** ombro, lombar, pescoço e punho em texto, sem exibir lesão.

## Tela 2.6 — Caso 1 · parte 3: o que resolve · 0:22
**Narração (voz):**
"O que resolve? Posicionador de solda para girar a peça em vez de girar o corpo; bancada ou cavalete na altura de quem solda; apoio para o braço em trabalhos longos; e revezamento quando a solda é demorada. Se a única forma de fazer a junta é se retorcer, o problema é do processo — e é isso que vai para a AEP."

**Imagem (IA):** o mesmo soldador soldando a peça montada num posicionador inclinado, que gira a junta para cima, com o tronco ereto e o braço apoiado; ao fundo, cavalete na altura da bancada e colega trabalhando em outro posto.
**Animação:** o posicionador gira a peça e o contorno do soldador se alinha; entram os ícones de bancada, apoio de braço e revezamento.
**Cena:** aproxima · texto em 0:10
**Texto na tela:** "Se só dá para fazer se retorcendo, o problema é do processo."
**Acessibilidade:** as quatro medidas em lista de texto.

## Tela 2.7 — Postura mantida · parte 1: o risco sem acidente · 0:19
**Narração (voz):**
"Tem um risco que ninguém fotografa porque não tem acidente: é a postura mantida por tempo prolongado. O corpo foi feito para alternar. Quando você fica em pé quatro horas seguidas, a panturrilha deixa de bombear o sangue direito, o pé incha, a lombar cansa de sustentar o mesmo ângulo."

**Imagem (IA):** operadora em pé na bancada de montagem, mãos ocupadas com uma peça, apoiada nos dois pés; relógio grande na parede ao fundo, luz natural de janela industrial.
**Animação:** o relógio avança em círculos rápidos enquanto a figura permanece imóvel; o contorno marca panturrilha, pé e lombar.
**Cena:** direita · texto em 0:09
**Texto na tela:** "Postura parada também adoece."
**Acessibilidade:** legenda; o tempo de exposição descrito em texto.

## Tela 2.8 — Postura mantida · parte 2: até a postura correta adoece · 0:19
**Narração (voz):**
"Quando fica sentado seis horas, a musculatura das costas relaxa, o disco recebe carga constante, o pescoço vai para frente. E o detalhe cruel: a postura 'correta' mantida por horas também adoece — porque o problema não é o ângulo, é a ausência de mudança."

**Imagem (IA):** a mesma operadora sentada em cadeira alta na bancada, ombros curvados e pescoço projetado para frente, olhando a peça; ao lado, banco sem apoio lombar e prancheta com a tarefa do dia.
**Animação:** o contorno acompanha a curva das costas e do pescoço; um contador de horas sobe no canto.
**Cena:** esquerda · texto em 0:09
**Texto na tela:** "O problema não é o ângulo: é a falta de mudança."
**Acessibilidade:** legenda; as duas situações descritas em texto.

## Tela 2.9 — Postura mantida · parte 3: o que resolve é mudar · 0:23
**Narração (voz):**
"Por isso a medida de controle é alternância: sentar e levantar, apoiar um pé no descanso, usar tapete anti-fadiga, trocar de tarefa, fazer pausa curta e frequente. Se o posto não permite variar a posição, ele precisa de ajuste. E se o trabalho é em pé o dia inteiro, o apoio de um pé só já muda a carga na coluna."

**Imagem (IA):** a mesma operadora em três posições na bancada: em pé apoiada nos dois pés, em pé com um pé no descanso e sentada em banco alto; tapete anti-fadiga no piso e relógio na parede.
**Animação:** o relógio avança e a figura muda de posição a cada ciclo; contorno vetorial mostra a transferência de carga do pé para o quadril.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Postura boa é postura que muda."
**Acessibilidade:** as três posições e as medidas descritas em texto.

## Tela 2.10 — Caso 2 · parte 1: o operador parado no mesmo lugar · 0:20
**Narração (voz):**
"Segundo caso, e esse é traiçoeiro: quem fica parado no mesmo local por horas. Pode ser vigilância de painel, pode ser quem espera a peça chegar, pode ser quem segura a mangueira, pode ser quem fica na balança esperando o caminhão. O corpo está parado, mas ele está trabalhando — sustentando o próprio peso e a atenção."

**Imagem (IA):** operador em pé junto a um painel de controle num canto de galpão industrial, olhando uma esteira vazia que se perde ao fundo; chão de concreto e luz fria.
**Animação:** contorno vetorial na sola dos pés e na lombar; o painel pisca sem que o operador se mova.
**Cena:** aproxima · texto em 0:09
**Texto na tela:** "Corpo parado também é corpo trabalhando."
**Acessibilidade:** legenda; o caso descrito em texto abaixo da cena.

## Tela 2.11 — Caso 2 · parte 2: a espera cobrada vira tensão · 0:19
**Narração (voz):**
"E quando a espera é longa e cobrada, entra outra camada: a demora deixa a pessoa tensa. Ela não pode sair, não pode sentar, não pode se distrair, e a chefia pergunta por que a produção não rendeu. Isso já não é só risco físico, é organização do trabalho."

**Imagem (IA):** o mesmo operador diante do painel, agora com um supervisor ao fundo segurando prancheta e apontando para o painel; a esteira continua vazia; postura tensa, ombros levantados.
**Animação:** a prancheta e o relógio entram em destaque; uma linha vetorial liga o supervisor ao operador.
**Cena:** afasta · texto em 0:09
**Texto na tela:** "Espera cobrada não é só risco físico."
**Acessibilidade:** legenda; a cena descrita em texto.

## Tela 2.12 — Caso 2 · parte 3: paciência não é medida de controle · 0:23
**Narração (voz):**
"O que resolve não é 'ter paciência': é dar apoio para o corpo — banco, apoio de pé, superfície de descanso —, prever alívio de postura em intervalos curtos, permitir pequenos deslocamentos, e escalar o efetivo de modo que a espera não seja uma punição. Trabalho de espera também precisa de pausa e de rodízio."

**Imagem (IA):** o mesmo posto com banco alto, apoio de pé e superfície de descanso ao lado do painel; um colega chega para revezar e o primeiro operador se afasta caminhando.
**Animação:** o relógio avança vinte minutos sem que a figura se mova na cena antiga; na cena corrigida a figura alterna posição e o colega entra.
**Cena:** afasta · texto em 0:10
**Texto na tela:** "Esperar também precisa de pausa e rodízio."
**Acessibilidade:** as medidas em lista de texto.

## Tela 2.13 — Postura forçada: agachar, ajoelhar, braço no alto · 1:00
**Narração (voz):**
"Postura forçada é quando a tarefa obriga o corpo a sair da faixa confortável e ficar lá: agachado para apertar um parafuso rente ao piso, ajoelhado para fazer acabamento, deitado de barriga para baixo embaixo de uma máquina, com o braço acima do ombro para alcançar uma fixação no teto, ou curvado o dia inteiro para colher, separar e classificar. Uma vez, tudo bem. O problema é a repetição e a duração. Agachado, o joelho recebe várias vezes o peso do corpo; ajoelhado em piso duro, a bursa inflama; braço acima do ombro por tempo, o ombro comprime tendão; curvado por horas, a lombar paga. As medidas são conhecidas e baratas: elevar a peça a uma altura de trabalho, usar banco baixo com rodízio em vez de agachar, joelheira em serviço de piso, plataforma em vez de escada para serviço alto, mesa de seleção na altura da cintura em vez do chão, e ferramenta com extensão para alcançar sem subir o braço. Postura forçada não se corrige com consciência: corrige-se com altura."

**Imagem (IA):** quatro recortes: mecânico agachado sob o veículo, trabalhador do campo curvado, colhendo e separando hortaliças numa mesa baixa rente ao chão, técnico com braço acima do ombro no teto, operador sentado em banco baixo com rodízio na mesma tarefa do primeiro recorte.
**Animação:** cada recorte recebe contorno vetorial na articulação sobrecarregada; o quarto recorte recebe verificação.
**Cena:** esquerda · texto em 0:26
**Texto na tela:** "Postura forçada não se corrige com consciência: corrige-se com altura."
**Acessibilidade:** os quatro recortes descritos em texto.

## Tela 2.14 — Caso 3 · parte 1: a escada de degrau fino · 0:32
**Narração (voz):**
"Terceiro caso, e esse mistura ergonomia com risco de queda: a escada com o degrau muito fino, com a pessoa em cima — a escada de mão apoiada no poste, a escada interna do silo, a escada do andaime. O degrau estreito não dá apoio ao pé inteiro; então a pessoa apoia só a ponta, a panturrilha queima em poucos minutos, ela começa a se equilibrar com a outra perna, encosta o corpo na parede, segura a ferramenta com uma mão e se apoia com a outra. Resultado: perde os três pontos de contato e passa a depender do equilíbrio. E aí vem a queda."

**Imagem (IA):** trabalhador em escada de alumínio com degraus estreitos, apoiando apenas a ponta do pé, ferramenta numa mão e a outra espalmada na parede; galpão com pé-direito alto.
**Animação:** a área de apoio do pé aparece como elipse vetorial pequena; cada ponto de contato perdido pisca em vermelho.
**Cena:** direita · texto em 0:14
**Texto na tela:** "Degrau estreito tira o apoio do pé inteiro."
**Acessibilidade:** legenda; cada passo da perda de apoio descrito em texto.

## Tela 2.15 — Caso 3 · parte 2: serviço demorado pede plataforma · 0:13
**Narração (voz):**
"A regra é simples: serviço demorado não se faz em escada. Se você precisa das duas mãos e de mais de poucos minutos, o certo é plataforma, andaime ou banco com plataforma."

**Imagem (IA):** plataforma pequena de trabalho montada ao lado da mesma parede, com guarda-corpo, piso amplo e bandeja de ferramentas; a escada aparece recolhida ao lado.
**Animação:** as duas opções entram lado a lado e a plataforma recebe verificação.
**Cena:** afasta · texto em 0:06
**Texto na tela:** "Escada é acesso. Trabalho demorado pede plataforma."
**Acessibilidade:** legenda; a regra em texto destacado.

## Tela 2.16 — Caso 3 · parte 3: três pontos de contato e mão livre · 0:15
**Narração (voz):**
"Em escada, mantenha sempre três pontos de contato, ferramenta em bolsa ou cinto, e nunca suba carregando peso nas mãos: suba a carga por corda ou por dois. Escada é meio de acesso, não posto de trabalho."

**Imagem (IA):** trabalhador subindo a escada com as duas mãos nos degraus, bolsa de ferramentas presa no cinto; ao lado, uma caixa sendo içada por corda desde o piso.
**Animação:** três pontos de contato são marcados por círculos vetoriais; a corda se estica e a caixa sobe.
**Cena:** esquerda · texto em 0:07
**Texto na tela:** "Em escada: três pontos de contato e mão livre."
**Acessibilidade:** legenda; a regra dos três pontos em texto.

## Tela 2.17 — Repetitividade · parte 1: o gesto pequeno, mil vezes · 0:28
**Narração (voz):**
"Repetitividade é o risco que se esconde no gesto pequeno. Apertar, encaixar, lixar, parafusar, cortar, embalar, desossar, classificar fruta — cada gesto é inofensivo, o problema é o ciclo curto repetido por horas. Quando o ciclo dura poucos segundos, o mesmo tendão, a mesma bainha, o mesmo nervo trabalham sem descanso, e o corpo não tem tempo de se recuperar entre uma repetição e outra."

**Imagem (IA):** close lateral de mãos com luva apertando um alicate numa linha de montagem; ao fundo, esteira em movimento desfocado e peças iguais enfileiradas.
**Animação:** o gesto se repete em ritmo acelerado três vezes; contorno vetorial pulsa no punho a cada ciclo.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Ciclo curto mais horas é tendão sem descanso."
**Acessibilidade:** legenda; o ciclo descrito em texto.

## Tela 2.18 — Repetitividade · parte 2: LER e DORT têm nome · 0:19
**Narração (voz):**
"É assim que nasce a LER e o DORT: começa com formigamento, perda de força, mão que trava de manhã, dor que passa no fim de semana e volta na segunda-feira. Tem nome, tem diagnóstico e tem relação com o trabalho. Quanto mais cedo você relata, mais simples é o tratamento."

**Imagem (IA):** operadora parada ao lado da bancada, tirando a luva e abrindo e fechando a mão, olhando para o próprio punho; esteira parada ao fundo, luz da manhã pela janela.
**Animação:** três marcadores aparecem ao lado da mão: formigamento, perda de força e travamento; nenhum deles mostra ferida.
**Cena:** aproxima · texto em 0:09
**Texto na tela:** "Formigamento e perda de força são sinal, não frescura."
**Acessibilidade:** os sinais de alerta em texto; sem exibir lesão.

## Tela 2.19 — Repetitividade · parte 3: reduzir força e dar pausa · 0:16
**Narração (voz):**
"As medidas não são heroicas: reduzir a força do aperto, escolher ferramenta com cabo adequado e mola de retorno, fixar a peça para usar as duas mãos, alternar grupos musculares, e pausa de recuperação dentro da jornada."

**Imagem (IA):** a mesma tarefa com a peça fixada em morsa e as duas mãos na ferramenta de cabo emborrachado; ao lado, mola de retorno na bancada e cronômetro de pausa.
**Animação:** o ritmo cai na cena corrigida e a peça aparece fixa; ícones de cabo, morsa e pausa entram em sequência.
**Cena:** direita · texto em 0:07
**Texto na tela:** "Reduza a força e dê pausa de recuperação."
**Acessibilidade:** as medidas em lista de texto.

## Tela 2.20 — Ritmo intenso · parte 1: rápido ou obrigado a ser rápido · 0:28
**Narração (voz):**
"Tem uma diferença enorme entre trabalhar rápido e ser obrigado a trabalhar rápido. No primeiro caso, você escolhe o momento de acelerar e o de recuperar. No segundo, quem define é a esteira, o cronômetro, o sistema, a fila. E aí o corpo perde a margem de ajuste: você não pode esperar o músculo responder, não pode trocar de posição na hora que precisa, não pode parar para resolver um problema."

**Imagem (IA):** esteira com peças passando rápido, operadora acompanhando com as duas mãos, cronômetro digital grande na parede e fila de peças acumulando ao lado.
**Animação:** a esteira acelera e o contorno da operadora fica travado na mesma posição; marcadores de tempo piscam.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Quem define o ritmo: você ou a esteira?"
**Acessibilidade:** legenda; a diferença descrita em texto.

## Tela 2.21 — Ritmo intenso · parte 2: a norma chama de organização · 0:17
**Narração (voz):**
"A norma chama isso de exigência de tempo e ritmo de trabalho, dentro da organização do trabalho, e manda considerar na avaliação. Repare que ritmo intenso não adoece só o corpo: ele aumenta erro, aumenta quase-acidente e aumenta a tensão."

**Imagem (IA):** sala de produção vista de longe: painel com indicadores, supervisor cronometrando e três postos em ritmo acelerado; nenhum texto legível nos painéis.
**Animação:** os três efeitos entram como marcadores: mais erro, mais quase-acidente, mais tensão.
**Cena:** afasta · texto em 0:08
**Texto na tela:** "Ritmo é organização do trabalho — e entra na avaliação."
**Acessibilidade:** legenda; os três efeitos em texto.

## Tela 2.22 — Ritmo intenso · parte 3: regular, folgar, revezar · 0:15
**Narração (voz):**
"As medidas são de engenharia e de gestão: regular a velocidade para o ritmo seguro, dar margem de folga no ciclo, prever pausa e revezamento, e dimensionar o efetivo para a meta — não a meta para o efetivo que sobrou."

**Imagem (IA):** botão de regulagem de velocidade ao alcance da operadora, com marcador de folga no ciclo; ao lado, dois colegas em revezamento e a esteira em ritmo moderado.
**Animação:** a esteira desacelera; a seta vetorial de ritmo recua e o marcador de folga no ciclo aparece.
**Cena:** afasta · texto em 0:07
**Texto na tela:** "Meta não pode ser maior que o corpo que produz."
**Acessibilidade:** as medidas em lista de texto.

## Tela 2.23 — Força e pega: a mão que aperta o turno inteiro · 0:53
**Narração (voz):**
"Força de preensão é aquela que ninguém mede e todo mundo usa: apertar alicate, girar chave, segurar peça, puxar gatilho, empurrar caixa. Quando a força exigida é alta e o tempo de recuperação é curto, o tendão do punho e do cotovelo inflamam. Some a isso um cabo fino, uma luva grossa demais, uma mão suja de óleo que escorrega — e a pessoa aperta ainda mais para compensar. A medida mais eficaz aqui é reduzir a força, não treinar a mão: ferramenta com cabo do diâmetro certo, mola de retorno, ferramenta elétrica no lugar da manual, peça fixada em morsa para não segurar com uma mão e apertar com a outra, luva com aderência. E, quando o aperto é inevitável, alternar a tarefa para dar descanso ao mesmo grupo muscular."

**Imagem (IA):** bancada com três ferramentas: cabo fino metálico, cabo emborrachado adequado e ferramenta elétrica; mão com luva de aderência; peça presa em morsa.
**Animação:** o aperto no cabo fino recebe X; o cabo adequado e a ferramenta elétrica recebem verificação; comparação de força representada por barra vetorial.
**Cena:** esquerda · texto em 0:22
**Texto na tela:** "Reduza a força — não treine a mão para aguentar mais."
**Acessibilidade:** legenda; comparação errado/certo em texto.

## Tela 2.24 — Vibração · parte 1: o risco que não se vê · 0:29
**Narração (voz):**
"Vibração de ferramenta é um risco que quase nunca entra na conversa e aparece em muita atividade: martelete, rompedor, lixadeira, motosserra, compactador, parafusadeira de impacto, furadeira de bancada, bomba de lama em plataforma, roçadeira e colhedora no campo. A vibração transmitida para a mão e o braço lesiona vaso, nervo e tendão — é a síndrome da vibração, com dormência, branqueamento dos dedos no frio e perda de sensibilidade."

**Imagem (IA):** trabalhador com rompedor em piso de concreto, luvas e protetor auricular, poeira levantando; galpão em obra com luz lateral.
**Animação:** linhas vetoriais de vibração emanam da ferramenta em direção à mão e ao braço.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Vibração de ferramenta também adoece."
**Acessibilidade:** legenda; as ferramentas citadas em texto.

## Tela 2.25 — Vibração · parte 2: os três agravantes e a defesa · 0:19
**Narração (voz):**
"E ela piora com três coisas: tempo de exposição, força de preensão alta e frio. O que se faz: escolher ferramenta com baixa vibração, manter manutenção em dia, usar luvas antivibração, aquecer as mãos, limitar o tempo contínuo e fazer revezamento."

**Imagem (IA):** bancada com ferramenta em manutenção, luvas antivibração, chave de aperto e um colega aquecendo as mãos perto da janela; a ferramenta vibratória parada ao lado.
**Animação:** as linhas de vibração diminuem conforme entram manutenção, luva e pausa; contador de tempo de exposição aparece no canto.
**Cena:** direita · texto em 0:09
**Texto na tela:** "Tempo, força e frio pioram tudo."
**Acessibilidade:** os três agravantes e as medidas em texto.

## Tela 2.26 — Vibração · parte 3: limite medido, não opinião · 0:16
**Narração (voz):**
"Existe limite de exposição medido em norma, no Anexo um da NR-09 — e ele é técnico, não é opinião. Se você trabalha o turno inteiro com ferramenta vibratória, procure o SESMT: isso precisa ser medido e controlado."

**Imagem (IA):** técnico de segurança com medidor de vibração acoplado à ferramenta, anotando em prancheta, ao lado do trabalhador; luz clara de galpão.
**Animação:** o medidor entra em destaque e o valor de exposição é comparado a uma barra de limite.
**Cena:** afasta · texto em 0:07
**Texto na tela:** "Vibração tem limite de exposição medido."
**Acessibilidade:** legenda; a orientação em texto destacado.

## Tela 2.27 — Transporte e distância: o que o Anexo I olha · 0:57
**Narração (voz):**
"O Anexo um da norma dezessete existe porque carregar não é só levantar: é a atividade inteira. Ele olha a distância percorrida, a frequência do transporte ao longo da jornada, a postura adotada no percurso, o tipo de pega, a possibilidade de uso de recurso mecânico e as condições do piso e do caminho. Ou seja: carregar dez quilos por dois metros, uma vez por hora, é uma coisa. Carregar dez quilos por vinte metros, seis vezes por hora, em rampa, com a carga na frente do corpo — ou subir com o saco pela escada do armazém, ou atravessar o terreiro até o caminhão — é outra completamente diferente. E tem um detalhe que a norma valoriza e a operação esquece: dividir a carga entre duas pessoas ou usar o equipamento disponível. O limite que vale para o seu posto está no procedimento da empresa, definido a partir da avaliação — não é número de internet nem opinião do colega mais forte. Na dúvida, o carrinho ganha."

**Imagem (IA):** vista aérea de galpão com rota marcada: trabalhador carregando caixa por corredor longo em rampa, e a mesma rota com carrinho de plataforma.
**Animação:** a rota é desenhada em overlay vetorial com a distância medida; o ícone de cronômetro marca a frequência; o carrinho substitui o transporte manual na cena corrigida.
**Cena:** direita · texto em 0:26
**Texto na tela:** "O Anexo I avalia a atividade, não o objeto."
**Acessibilidade:** os seis fatores do Anexo I em lista de texto.

## Tela 2.28 — Carga e altura: a combinação que mata · 0:56
**Narração (voz):**
"Tem uma combinação que precisa de atenção especial porque junta dois riscos e produz o pior desfecho: carga nas mãos e trabalho em altura. É o cara que sobe a escada com a caixa de ferramentas, o que desce o saco de material pela escada, o que carrega a peça na plataforma sem guarda-corpo, o que sobe no silo com a bolsa na mão. Nessa hora, o corpo todo muda o centro de gravidade, e a mão que deveria segurar o corrimão está ocupada. A regra é curta: em altura, as mãos ficam livres. Carga sobe por corda, por elevador de material, por bolsa no cinto, ou por duas pessoas — uma para a carga, outra para o acesso. E se o percurso exige carregar, ele precisa de piso firme, iluminação e guarda-corpo — não de equilíbrio. Ergonomia e segurança de altura se resolvem juntas, no mesmo planejamento."

**Imagem (IA):** trabalhador subindo escada com caixa de ferramentas nas duas mãos; ao lado, a mesma caixa sendo içada por corda enquanto o trabalhador sobe com as duas mãos livres.
**Animação:** o centro de gravidade aparece como ponto vetorial deslocado e depois centralizado; a linha da corda se estica na cena corrigida.
**Cena:** afasta · texto em 0:31
**Texto na tela:** "Em altura, as mãos ficam livres."
**Acessibilidade:** legenda; a regra em texto destacado.

## Tela 2.29 — Como enxergar · parte 1: as duas primeiras perguntas · 0:26
**Narração (voz):**
"Antes de fechar o módulo, seis perguntas para você levar para o seu setor — e elas servem para a prática em campo, no módulo sete. Primeira: alguém aqui levanta peso que passa do que o procedimento permite, e faz isso quantas vezes por hora? Segunda: alguém fica mais de duas horas na mesma posição, em pé, sentado ou agachado, sem poder variar?"

**Imagem (IA):** operadora em pé ao lado da bancada observando o próprio posto, com caixa de papelão na bancada e cronômetro de parede; luz natural.
**Animação:** os dois primeiros cartões numerados se acendem em sequência.
**Cena:** esquerda · texto em 0:12
**Texto na tela:** "1 · peso fora do previsto   2 · mais de 2 h na mesma posição"
**Acessibilidade:** as duas perguntas em texto, numeradas.

## Tela 2.30 — Como enxergar · parte 2: as outras quatro perguntas · 0:29
**Narração (voz):**
"Terceira: tem tarefa que obriga a se retorcer, esticar o pescoço ou levantar o braço acima do ombro? Quarta: tem gesto que se repete em ciclo curto, de menos de trinta segundos, por horas seguidas? Quinta: tem trabalho em escada ou plataforma que dura mais do que alguns minutos? Sexta: quem faz essas tarefas está usando o recurso mecânico que existe, ou o carrinho está parado no almoxarifado?"

**Imagem (IA):** seis cartões numerados sobre a bancada, cada um com um ícone-objeto: caixa, cronômetro, silhueta retorcida, mão repetindo gesto, escada, carrinho.
**Animação:** os cartões três a seis se acendem em sequência, cada um com uma marca de verificação.
**Cena:** direita · texto em 0:13
**Texto na tela:** "3 · torção e braço alto   4 · ciclo curto   5 · escada demorada   6 · recurso parado"
**Acessibilidade:** as quatro perguntas em texto, numeradas.

## Tela 2.31 — Como enxergar · parte 3: perigo encontrado entra na avaliação · 0:14
**Narração (voz):**
"Se você respondeu sim para qualquer uma, achou um perigo — e perigo encontrado entra na avaliação, com foto, medida e nome. Não precisa saber o nome técnico: precisa mostrar o que acontece."

**Imagem (IA):** técnico fotografando um posto com o celular e anotando em prancheta; trena e fita métrica na bancada, ao lado de uma foto impressa do posto.
**Animação:** a foto entra no papel com marcador de medida; ícones de foto, medida e nome aparecem.
**Cena:** afasta · texto em 0:06
**Texto na tela:** "Não precisa do nome técnico: precisa mostrar o que acontece."
**Acessibilidade:** legenda; orientação em texto.

## Tela 2.32 — Fechamento: os três gatilhos · 0:56
**Narração (voz):**
"Fechando o módulo, guarde três gatilhos. O primeiro é o gatilho do peso: se a carga passa do previsto, ou é pega longe do corpo, ou é repetida demais, ela sai da mão e vai para o recurso mecânico ou para a segunda pessoa. O segundo é o gatilho da posição: se você não consegue variar de posição durante o turno, o posto está errado — e a solução é altura, apoio, banco ou alternância, não força de vontade. O terceiro é o gatilho do tempo: se a dor passa no fim de semana e volta na segunda, o problema é do trabalho, não do seu corpo. Repare que em nenhum dos três a resposta é 'se cuide'. A resposta é: registra, mostra e pede a correção do posto. Isso é o que a norma chama de medida de prevenção — e é obrigação da empresa, não sua."

**Imagem (IA):** três ícones grandes em sequência sobre fundo neutro: caixa com cota, silhueta com apoio de pé, calendário com marca no fim de semana; operadora ao fundo observando o próprio posto.
**Animação:** os três ícones entram um a um com contorno vetorial; cartela final com a frase-resumo.
**Cena:** aproxima · texto em 0:24
**Texto na tela:** "Peso · posição · tempo: os três gatilhos."
**Acessibilidade:** os três gatilhos em texto na cartela final.

### Quiz do Módulo 2

**1. A mesma carga de 20 kg aumenta muito o risco quando:**
a) É pegada junto ao corpo, na altura da cintura · b) É pegada longe do corpo, do piso, com torção de tronco · c) É transportada em carrinho · d) É dividida entre duas pessoas
**Correta:** b
*Feedback:* "Distância, altura de origem e torção multiplicam a força na coluna. O peso é só uma das cinco parcelas da conta."

**2. O soldador que se retorce para alcançar a junta demonstra que:**
a) Falta técnica de solda ao trabalhador · b) O posto está inadequado: a peça deveria estar na altura e no ângulo de quem solda · c) O trabalhador precisa de mais alongamento · d) O problema é somente de EPI
**Correta:** b
*Feedback:* "O corpo compensa o que o posto não oferece. Posicionador, altura correta e apoio de braço resolvem a causa."

**3. Sobre postura mantida por tempo prolongado, é correto afirmar:**
a) Basta manter a postura correta o turno inteiro · b) Só a postura curvada é prejudicial · c) Mesmo a postura correta, mantida por horas, adoece: o que protege é a alternância de posição · d) É um risco sem relação com ergonomia
**Correta:** c
*Feedback:* "O problema é a ausência de mudança. Alternar, apoiar o pé e fazer pausas curtas frequentes reduz a carga."

**4. Em serviço que exige as duas mãos e dura mais de poucos minutos em altura, o correto é:**
a) Subir na escada apoiando o corpo na parede · b) Trabalhar na escada com a ferramenta entre os dedos · c) Usar plataforma, andaime ou banco com plataforma, mantendo as mãos livres · d) Pedir a um colega para segurar a escada e trabalhar com as duas mãos mesmo assim
**Correta:** c
*Feedback:* "Escada é meio de acesso. Trabalho demorado pede plataforma, com guarda-corpo e bandeja de ferramentas."

**5. A medida mais eficaz para risco de força de preensão elevada é:**
a) Treinar a musculatura da mão · b) Reduzir a força exigida: cabo adequado, mola de retorno, ferramenta elétrica e peça fixada · c) Aumentar a espessura da luva · d) Trabalhar mais rápido para reduzir o tempo de exposição
**Correta:** b
*Feedback:* "Controle na fonte: menos força exigida. Luva grossa demais chega a piorar a pega."

**6. Qual observação de campo indica risco ergonômico a ser registrado na AEP?**
a) Trabalhador usando o carrinho disponível · b) Operador parado no mesmo posto por horas, sem possibilidade de variar a posição · c) Pausa de recuperação computada na jornada · d) Peça fixada em morsa para uso das duas mãos
**Correta:** b
*Feedback:* "Postura mantida sem alternância, com espera cobrada, é perigo de origem física e organizacional: entra na avaliação com foto e relato."

---

---

# MÓDULO 3 — Riscos cognitivos e organizacionais
**Base:** NR-17, itens 17.4 (organização do trabalho: normas de produção, modo operatório, exigência de tempo, ritmo, conteúdo das tarefas e aspectos cognitivos) e 17.5.2; NR-01, itens 1.5.3.2.1 e 1.5.3.3
**Objetivo:** ao final, o trabalhador e a liderança reconhecem que carga mental, pressão por meta, falta de pausa, falta de autonomia e falta de clareza são riscos previstos em norma — e sabem qual medida pedir.
**Carga:** 11:32 · 28 telas · quiz de 5 questões


## Tela 3.1 — Carga mental · parte 1: o risco que não aparece no exame · 0:32
**Narração (voz):**
"Até aqui falamos do que se vê: peso, postura, repetição. Agora vamos falar do que não se vê e quase ninguém mede — o risco cognitivo. É o esforço de perceber, decidir, lembrar e manter a atenção. Quem opera um painel com trinta variáveis faz isso. Quem confere carga no caminhão, peça por peça, na conferência do recebimento, faz isso. Quem planeja a etapa seguinte enquanto a atual ainda está rodando também faz isso."

**Imagem (IA):** operadora diante de painel com muitos indicadores acesos, postura atenta, luz fria de galpão; ao fundo, colegas em postos de conferência.
**Animação:** os indicadores acendem em sequência e se acumulam sobre a operadora; contorno vetorial marca os quatro esforços: perceber, decidir, lembrar, atentar.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Carga mental: perceber, decidir, lembrar, atentar."
**Acessibilidade:** os quatro esforços cognitivos em texto.

## Tela 3.2 — Carga mental · parte 2: o cansaço que o fim de semana não resolve · 0:16
**Narração (voz):**
"A carga mental não aparece no exame admissional, não aparece na foto do posto e não dói num lugar só — ela aparece como esquecimento, irritabilidade, erro bobo, dificuldade de concentração e cansaço que não passa no fim de semana."

**Imagem (IA):** operadora no fim do turno no galpão, prancheta de conferência ao lado da esteira, pilha de fichas de produção sobre a bancada metálica; luz baixa de fim de tarde.
**Animação:** quatro marcadores vetoriais entram um a um ao lado dela (esquecimento, irritabilidade, erro, cansaço) sem texto legível, só ícones simples.
**Cena:** direita · texto em 0:10
**Texto na tela:** "O cansaço que o fim de semana não resolve."
**Acessibilidade:** os cinco sinais descritos em texto.

## Tela 3.3 — Carga mental · parte 3: risco ocupacional, não estresse pessoal · 0:27
**Narração (voz):**
"E aqui está o ponto: a norma dezessete manda considerar os aspectos cognitivos que possam comprometer a segurança e a saúde do trabalhador. Ou seja, isso não é estresse pessoal, é risco ocupacional que tem que entrar na avaliação do posto. Se o seu trabalho exige atenção o tempo todo e ninguém considera isso no dimensionamento, o problema está na organização — não na sua capacidade."

**Imagem (IA):** sala de reunião no container do canteiro: técnica de segurança e gestor com prancheta de avaliação e maquete simples da obra; pela janela, a estrutura em construção.
**Animação:** o número de indicadores acesos cai no painel ao fundo; a expressão dos dois à mesa muda de franzida para atenta.
**Cena:** afasta · texto em 0:13
**Texto na tela:** "Carga mental é risco previsto na NR-17."
**Acessibilidade:** legenda destacada; a frase-chave também em texto.

## Tela 3.4 — Sobrecarga · parte 1: as duas caras do excesso · 0:21
**Narração (voz):**
"A sobrecarga tem duas caras. A primeira é quantidade: tarefa demais para o tempo disponível. A segunda, mais comum e mais silenciosa, é acúmulo de função: a pessoa que era da produção hoje também confere, também abastece, também treina o novato, porque saiu gente e ninguém repôs."

**Imagem (IA):** bancada com três pilhas de documentos e uma operadora só, atendendo telefone e conferindo ao mesmo tempo; cadeira vazia ao lado com crachá sobre a mesa.
**Animação:** as três pilhas crescem; ícones vetoriais de funções se empilham sobre a mesma pessoa.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Saiu gente e ninguém repôs."
**Acessibilidade:** as duas caras da sobrecarga em texto.

## Tela 3.5 — Sobrecarga · parte 2: meta que sobe sem recurso · 0:21
**Narração (voz):**
"Some a isso a pressão por meta — e repare que meta não é problema em si; o problema é a meta que sobe sem que o efetivo, o recurso ou o processo subam junto. Aí acontece o que todo mundo já viu: a pessoa pula etapa, deixa de checar, improvisa, e o quase-acidente passa a ser rotina."

**Imagem (IA):** quadro branco com gráfico de meta subindo em curva e uma linha de efetivo reta embaixo, sem texto legível; operadora olhando o quadro com prancheta na mão.
**Animação:** a curva da meta sobe; a linha do efetivo fica reta; um marcador vetorial pisca no ponto onde as duas se separam.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Meta que sobe sem recurso é risco, não desafio."
**Acessibilidade:** legenda; a ideia da curva em texto.

## Tela 3.6 — Sobrecarga · parte 3: medidas de gestão · 0:31
**Narração (voz):**
"A norma trata isso como exigência de tempo e normas de produção, que são itens da organização do trabalho — e manda que todo sistema de avaliação de desempenho para efeito de remuneração considere as repercussões sobre a saúde. As medidas são de gestão: dimensionar o efetivo para a meta, definir prioridade quando não dá para fazer tudo, e registrar o que não foi possível fazer. Não deu com dado é argumento técnico; não deu calado é risco assumido por você."

**Imagem (IA):** mesa do encarregado no container do canteiro, três pilhas de papel distribuídas entre três trabalhadores de capacete; quadro de prioridades com cartões coloridos.
**Animação:** as pilhas se dividem em três e diminuem de altura; os cartões do quadro de prioridades se organizam em colunas.
**Cena:** esquerda · texto em 0:16
**Texto na tela:** "\"Não deu\" com dado é argumento técnico."
**Acessibilidade:** as três medidas de gestão em texto.

## Tela 3.7 — Falta de pausa · parte 1: pausa é medida de controle · 0:29
**Narração (voz):**
"Pausa é medida de controle, não benfeitoria — e a diferença é jurídica, não é de discurso. A norma manda adotar duas ou mais medidas de prevenção para o ritmo e a repetição: pausas computadas como tempo de trabalho efetivo, alternância de atividades, ou mudança na forma de executar. E, quando não é possível mudar a execução nem a organização, as pausas e a alternância passam a ser obrigatórias."

**Imagem (IA):** linha de produção com relógio de parede grande e operadora saindo do posto em direção a uma área de descanso simples, com água e cadeiras; supervisor ao fundo com prancheta.
**Animação:** o relógio vetorial marca um intervalo curto; um marcador de pausa acende no quadro do supervisor.
**Cena:** direita · texto em 0:15
**Texto na tela:** "Pausa computada é tempo de trabalho."
**Acessibilidade:** a regra da pausa computada na jornada em texto.

## Tela 3.8 — Falta de pausa · parte 2: curta e frequente protege mais · 0:26
**Narração (voz):**
"Para a pausa valer, ela tem que ser usufruída fora do posto e não pode vir acompanhada de aumento da cadência — produzir mais antes para compensar não é pausa. E tem um detalhe que muda o resultado: pausa curta e frequente protege mais do que pausa longa e rara. Cinco minutos a cada hora recuperam mais do que trinta no fim do turno, porque o corpo se recupera no intervalo entre esforços."

**Imagem (IA):** dois painéis lado a lado na mesma parede de oficina: à esquerda, vários intervalos curtos marcados num relógio; à direita, um único intervalo longo no fim; operadora em pé, bebendo água na área de descanso.
**Animação:** no painel da esquerda, marcadores curtos aparecem repetidamente; no da direita, um só marcador no final, apagado.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Pausa curta e frequente protege mais."
**Acessibilidade:** os dois requisitos da pausa em texto.

## Tela 3.9 — Falta de pausa · parte 3: a pausa que nunca volta · 0:27
**Narração (voz):**
"E tem o padrão que a gente vê em todo lugar: quando a produção aperta, a primeira coisa cortada é a pausa. Só que ela não desaparece — vira dor nas costas, erro de leitura, discussão no setor e atestado. Se a pausa do seu setor é sempre a primeira a cair, isso precisa ser registrado: é supressão de medida de controle, e medida de controle suprimida é risco assumido pela empresa."

**Imagem (IA):** linha de produção acelerada, operadora permanecendo no posto no horário em que sairia, quadro de pausas na parede com os marcadores apagados; ao lado, prancheta de registro com anotações feitas à mão.
**Animação:** o contador de pausas do quadro fica zerado enquanto a esteira acelera; depois, a prancheta de registro se destaca com um marcador vetorial.
**Cena:** esquerda · texto em 0:16
**Texto na tela:** "Pausa suprimida é risco assumido pela empresa."
**Acessibilidade:** legenda; o encadeamento descrito em texto.

## Tela 3.10 — Trabalho noturno · parte 1: o relógio que não muda de escala · 0:29
**Narração (voz):**
"Trabalho noturno é um risco que a pessoa sente no corpo inteiro. O corpo humano tem um relógio biológico que não muda de escala: à noite, a temperatura cai, a atenção oscila, a digestão desacelera e o sono vem. Quem trabalha no turno da noite luta contra isso todos os dias — e não é falta de costume. E no regime embarcado, ou na refinaria e na usina que não param, a noite se soma ao confinamento e ao turno longo."

**Imagem (IA):** dois painéis: sala de controle à noite, operador de capacete no painel e relógio de parede marcando três horas; ao lado, refinaria e usina iluminadas à noite, com torres, tubulações e vapor sob o céu escuro.
**Animação:** o ponteiro do relógio vetorial avança até a madrugada; uma curva simples de atenção desenha a queda.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "O relógio biológico não muda de escala."
**Acessibilidade:** legenda; os efeitos noturnos descritos em texto.

## Tela 3.11 — Trabalho noturno · parte 2: a conta aparece no corpo · 0:19
**Narração (voz):**
"E a conta aparece como sono ruim durante o dia, irritabilidade, ganho de peso, pressão alta e mais erro nas horas de baixa do relógio — principalmente entre três e cinco da manhã. Jornada longa e hora extra frequente pioram tudo, porque tiram justamente o tempo de recuperação."

**Imagem (IA):** alojamento de obra com beliche e cortina fina, trabalhador de uniforme tentando dormir de dia; ao lado, o mesmo trabalhador na obra com olheiras e um erro simples.
**Animação:** a curva vetorial de atenção mergulha no vale entre três e cinco horas e um marcador de erro aparece nesse ponto.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Entre 3 e 5 da manhã, o corpo está no fundo do poço."
**Acessibilidade:** os efeitos descritos em lista de texto.

## Tela 3.12 — Trabalho noturno · parte 3: o que a empresa pode fazer · 0:29
**Narração (voz):**
"As medidas são organizacionais: escala que respeite o descanso entre turnos, limite de hora extra, rodízio planejado, pausa maior nas horas críticas, ambiente bem iluminado à noite e escuro no descanso. E existe uma medida individual que muita empresa ignora: quem trabalha à noite precisa entrar no acompanhamento de saúde do PCMSO. Não é frescura de quem não se acostumou — é fisiologia."

**Imagem (IA):** sala de descanso com iluminação baixa e beliche, quadro de escalas na parede com faixas coloridas sem texto legível; técnico de segurança conversando com dois operadores do turno da noite.
**Animação:** as faixas do quadro de escalas se reorganizam mostrando o intervalo entre turnos; um marcador de pausa aparece nas horas críticas.
**Cena:** afasta · texto em 0:15
**Texto na tela:** "Quem trabalha à noite entra no PCMSO."
**Acessibilidade:** as medidas em texto na cartela.

## Tela 3.13 — Monotonia · parte 1: o trabalho fácil demais · 0:17
**Narração (voz):**
"Tem um risco que parece o contrário de tudo o que falamos: o trabalho fácil demais. Quando a tarefa é fragmentada ao extremo — a pessoa só encaixa uma peça, só aperta um botão, só cola uma etiqueta, só separa um pedido — o corpo repete e a cabeça desliga."

**Imagem (IA):** operadora apertando o mesmo botão numa esteira, olhar distante, gesto idêntico ao anterior; bancada limpa e monótona, luz uniforme.
**Animação:** o gesto único se repete em loop, com rastro vetorial do mesmo movimento.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "O corpo repete e a cabeça desliga."
**Acessibilidade:** os três exemplos de tarefa fragmentada em texto.

## Tela 3.14 — Monotonia · parte 2: atenção reduzida, erro à vista · 0:21
**Narração (voz):**
"Parece conforto, mas não é: monotonia reduz a atenção, e atenção reduzida em tarefa repetitiva é exatamente onde o erro acontece. A pessoa cansa mais rápido, perde noção do tempo, sente sonolência no meio do turno e, ao mesmo tempo, não tem nenhuma margem para decidir nada."

**Imagem (IA):** mesma operadora com a cabeça apoiada na mão, peça mal encaixada na esteira passando adiante; relógio de parede grande ao fundo.
**Animação:** os ponteiros do relógio andam rápido; a peça com defeito passa com um contorno vetorial destacando o erro.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Atenção reduzida é onde o erro acontece."
**Acessibilidade:** os sinais da monotonia em texto.

## Tela 3.15 — Monotonia · parte 3: dar conteúdo à tarefa · 0:22
**Narração (voz):**
"A norma trata isso como conteúdo das tarefas. E a medida não é animar a equipe: é dar conteúdo — rotação entre tarefas diferentes, incluir conferência e registro na função, deixar a pessoa participar do ajuste do próprio posto. Trabalho que não usa a cabeça adoece tanto quanto trabalho que exige demais dela."

**Imagem (IA):** mesma linha com a operadora alternando entre conferência, ajuste da altura da bancada e abastecimento, três estações próximas; colega ao lado na mesma rotina.
**Animação:** três tarefas diferentes se alternam num relógio vetorial; a expressão muda de apática para atenta.
**Cena:** afasta · texto em 0:13
**Texto na tela:** "Dar conteúdo é a medida."
**Acessibilidade:** as três medidas em texto.

## Tela 3.16 — Autonomia · parte 1: decidir sobre o próprio trabalho · 0:20
**Narração (voz):**
"Autonomia é poder decidir sobre o próprio trabalho: a ordem das tarefas, o momento de uma pausa curta, o ajuste do posto, o pedido de ajuda. Parece detalhe, mas é um dos fatores de risco mais estudados: a combinação de muita exigência com pouquíssimo controle é a que mais adoece."

**Imagem (IA):** operadora de pé no posto, mão no comando de ajuste da bancada, olhando o próprio espaço de trabalho; colega aguardando ao lado com uma peça na mão.
**Animação:** quatro marcadores vetoriais aparecem ao redor do posto, cada um apontando uma decisão possível.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "Muita exigência com pouco controle adoece."
**Acessibilidade:** as quatro decisões em texto.

## Tela 3.17 — Autonomia · parte 2: exigência alta, controle baixo · 0:25
**Narração (voz):**
"Repare na lógica: exigência alta com controle alto, a pessoa dá conta e até cresce. Exigência alta com controle baixo é desgaste puro. E controle baixo aparece de formas muito concretas: não pode parar a linha, não pode chamar manutenção sem autorização, não pode sair do posto sem avisar, não pode mudar a altura da bancada sem pedir."

**Imagem (IA):** operadora com a mão no botão de parada da linha, olhando para o supervisor ao fundo; ao lado, a mesma cena com o botão acionado e um técnico de manutenção chegando.
**Animação:** o botão de parada recebe uma tarja de bloqueio na primeira cena e fica livre na segunda.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Exigência alta + controle baixo = desgaste."
**Acessibilidade:** os quatro exemplos de falta de controle em texto.

## Tela 3.18 — Autonomia · parte 3: margem de decisão documentada · 0:21
**Narração (voz):**
"A medida é organizacional: dar margem de decisão documentada, criar canal direto com manutenção, permitir a pausa curta sem pedir licença, e incluir o trabalhador na mudança de layout e de processo. Quem executa sabe onde o processo trava — deixar essa informação sem uso é desperdício e risco."

**Imagem (IA):** grupo pequeno em volta de uma bancada com planta baixa simples sobre a mesa, operadora apontando um ponto do desenho; técnico de segurança anotando.
**Animação:** um ponto de travamento é marcado na planta com contorno vetorial e o traçado do layout muda de posição.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Quem executa sabe onde o processo trava."
**Acessibilidade:** as quatro medidas em texto.

## Tela 3.19 — Clareza de função: quem responde pelo quê · 1:00
**Narração (voz):**
"Falta de clareza de função é quando ninguém sabe exatamente o que é seu, o que é do colega e o que é do chefe. Na prática aparece assim: a pessoa faz tarefa que não é dela porque sempre foi assim, responde por resultado sem ter autoridade para decidir, e descobre no dia do problema que a responsabilidade era dela e ninguém tinha avisado. Isso desgasta muito e é risco organizacional clássico. A norma entra pelo conteúdo das tarefas e pelos aspectos cognitivos: uma função mal definida obriga a pessoa a decidir o tempo todo o que ela deveria apenas executar, e cada uma dessas decisões consome atenção. As medidas são simples e baratas: descrição de função escrita e discutida com quem executa, definição de quem decide o quê, e um combinado claro sobre o que fazer quando surge tarefa fora do previsto. Descrição de função que fica no RH e nunca chega ao posto não serve para nada."

**Imagem (IA):** quadro de funções na parede com dois nomes sobrepostos; operadora e colega apontando dúvida; à direita, descrição de função impressa na bancada com responsabilidades destacadas.
**Animação:** os nomes sobrepostos se separam em blocos distintos na cena corrigida.
**Cena:** esquerda · texto em 0:26
**Texto na tela:** "Responsabilidade sem autoridade adoece."
**Acessibilidade:** legenda; os três sinais em texto.

## Tela 3.20 — Conflito de ordens · parte 1: dois chefes, uma tarefa · 0:20
**Narração (voz):**
"Conflito de ordens é quando a mesma pessoa recebe comandos diferentes sobre a mesma tarefa: o supervisor manda acelerar, a qualidade manda refazer, o planejamento manda mudar a sequência. O trabalhador fica no meio, sem saber qual ordem vale — e, quando escolhe, erra com alguém."

**Imagem (IA):** operadora entre dois supervisores que apontam para lados opostos, peça na mão; ambiente de linha de montagem com máquinas ao fundo.
**Animação:** duas setas vetoriais opostas se chocam sobre a trabalhadora, que oscila de lado a lado.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Uma tarefa, duas ordens."
**Acessibilidade:** as três ordens conflitantes em texto.

## Tela 3.21 — Conflito de ordens · parte 2: desgaste sem solução individual · 0:16
**Narração (voz):**
"Esse é um dos desgastes mais rápidos que existem, porque não tem solução individual: por mais que a pessoa se esforce, ela sempre vai desagradar um dos lados. E o custo não fica só no humor — fica na decisão errada tomada com pressa."

**Imagem (IA):** mesma operadora com os ombros tensos, olhando para os dois lados ao mesmo tempo, peça ainda na mão; um dos supervisores de costas, saindo.
**Animação:** as duas setas continuam opostas e uma marca vetorial de tensão aparece sobre os ombros.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Não existe solução individual."
**Acessibilidade:** legenda; a ideia do desgaste em texto.

## Tela 3.22 — Conflito de ordens · parte 3: responsável único e direito de recusa · 0:28
**Narração (voz):**
"A medida é de estrutura: definir um responsável único por turno, um canal único de prioridade, e uma regra escrita sobre o que prevalece quando a ordem de produção conflita com a de segurança. E vale o marco legal: a norma um trata do direito de recusa diante de risco grave e iminente — quando a ordem manda fazer algo perigoso, a segurança prevalece e a recusa é legítima, não é insubordinação."

**Imagem (IA):** um único supervisor com quadro de prioridades definido, operadora ao lado confirmando; na parede, cartaz simples de segurança sem texto legível.
**Animação:** uma única seta vetorial aponta a prioridade; a segunda seta desaparece do quadro.
**Cena:** afasta · texto em 0:15
**Texto na tela:** "Uma tarefa, uma ordem. Segurança prevalece."
**Acessibilidade:** a regra de prevalência da segurança em texto.

## Tela 3.23 — Da conversa à medida · parte 1: como se escreve uma medida · 0:32
**Narração (voz):**
"Agora o que interessa: como transformar esse papo em ação que a fiscalização reconhece e o trabalhador sente. Quatro exemplos de medida organizacional, do jeito que se escreve no plano de ação. Primeiro: reduzir a meta horária do setor de embalagem de cento e vinte para cem peças, responsável gerência de produção, prazo sessenta dias. Segundo: instituir pausa de cinco minutos a cada sessenta, computada na jornada, com registro em ponto."

**Imagem (IA):** quadro de plano de ação na parede com quatro linhas preenchidas à mão, sem texto legível; técnica de segurança explicando a um gestor, caneta na mão.
**Animação:** as duas primeiras linhas do quadro se preenchem uma a uma com marcadores vetoriais.
**Cena:** direita · texto em 0:14
**Texto na tela:** "O quê, o número, o responsável, o prazo."
**Acessibilidade:** as duas medidas de exemplo em texto.

## Tela 3.24 — Da conversa à medida · parte 2: o padrão das quatro linhas · 0:22
**Narração (voz):**
"Terceiro: definir responsável único por turno para priorização de tarefas, com regra escrita afixada. Quarto: incluir quem executa a tarefa na revisão do layout do setor, antes da implantação. Repare no padrão: o quê, com número quando possível, quem responde, quando fica pronto e como se verifica."

**Imagem (IA):** parede do canteiro com quadro de plano de ação de quatro linhas preenchidas à mão e quatro marcadores coloridos; encarregado e trabalhador lendo juntos.
**Animação:** as duas linhas restantes se preenchem; os quatro marcadores de verificação acendem em sequência.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "O quê · quem · quando · como verificar"
**Acessibilidade:** as duas medidas restantes em texto.

## Tela 3.25 — Da conversa à medida · parte 3: intenção não é medida · 0:23
**Narração (voz):**
"Medida sem responsável e sem prazo não é medida, é intenção. E medida organizacional, quando bem escrita, é a mais barata de todas — muitas vezes não custa equipamento, custa decisão. É por isso que ela é a primeira a ser cobrada numa auditoria: não tem como dizer que não deu, só tem como dizer que não quis."

**Imagem (IA):** mesa do canteiro com duas pranchetas, uma em branco e outra preenchida à mão, capacete e caneta ao lado; técnica de segurança comparando com o encarregado.
**Animação:** a prancheta em branco recebe uma marca vetorial de alerta; a preenchida recebe marca de verificação.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Medida sem responsável não é medida, é intenção."
**Acessibilidade:** legenda; a comparação descrita em texto.

## Tela 3.26 — Fechamento · parte 1: os dois primeiros sinais · 0:19
**Narração (voz):**
"Fechando o módulo, quatro sinais para reconhecer risco organizacional no seu setor. Um: sobrecarga — tarefa demais, gente de menos, meta que sobe sozinha. Dois: falta de pausa — a pausa é sempre a primeira a cair e nunca volta."

**Imagem (IA):** bancada com quatro cartões coloridos lado a lado, sem texto; técnica de segurança e gestor diante deles, os dois primeiros cartões em destaque.
**Animação:** os dois primeiros cartões entram em sequência e recebem marca de verificação.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "Sobrecarga · sem pausa"
**Acessibilidade:** os dois sinais em texto.

## Tela 3.27 — Fechamento · parte 2: os outros dois sinais · 0:27
**Narração (voz):**
"Três: falta de controle — você não pode parar, ajustar, chamar ajuda nem opinar. Quatro: falta de clareza — ninguém sabe bem quem responde pelo quê, e você recebe ordens contraditórias. Se algum desses quatro está presente, existe risco psicossocial de origem organizacional, e ele entra na avaliação e no plano de ação igual ao risco de peso e de postura."

**Imagem (IA):** mesma bancada com os quatro cartões agora todos marcados; ao fundo, prancha de avaliação aberta na mesa com o mesmo peso visual dos riscos físicos.
**Animação:** os dois últimos cartões acendem; os quatro se alinham em uma única fileira.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Sobrecarga · sem pausa · sem controle · sem clareza"
**Acessibilidade:** os quatro sinais em texto.

## Tela 3.28 — Fechamento · parte 3: do registro à decisão · 0:19
**Narração (voz):**
"Nenhum desses quatro se resolve com o trabalhador se cuidando melhor. Todos os quatro se resolvem com decisão de gestão — e o primeiro passo é registrar o que está acontecendo, com fato, data e nome do setor. Registro é o que transforma queixa em dado, e dado é o que obriga resposta."

**Imagem (IA):** operadora anotando numa prancheta simples em pé no setor, data e fatos à mão; ao lado, gestor recebendo a folha com atenção.
**Animação:** a prancheta recebe um contorno vetorial e o gestor assina ao pé da folha.
**Cena:** afasta · texto em 0:11
**Texto na tela:** "Fato, data e setor: registro é dado."
**Acessibilidade:** a orientação final em texto na cartela.

### Quiz do Módulo 3

**1. A NR-17, ao tratar de organização do trabalho, manda considerar:**
a) Apenas o mobiliário e os equipamentos · b) Normas de produção, modo operatório, exigência de tempo, ritmo, conteúdo das tarefas e aspectos cognitivos · c) Somente o peso movimentado no turno · d) Apenas o que o trabalhador relatar por escrito
**Correta:** b
*Feedback:* "O item 17.4 lista esses seis elementos. Carga mental e ritmo são risco ergonômico previsto em norma, não questão de perfil pessoal."

**2. Sobre pausas em atividade repetitiva e trabalho em telas:**
a) São benefício opcional · b) Podem ser compensadas com hora extra no fim do turno · c) São medida de controle, computadas na jornada, e a pausa curta e frequente protege mais · d) Só se aplicam a gestantes
**Correta:** c
*Feedback:* "A recuperação acontece no intervalo entre esforços. Cortar a pausa quando a produção aperta é suprimir medida de controle."

**3. A combinação que mais adoece, segundo os fatores de risco organizacionais, é:**
a) Exigência baixa com controle alto · b) Exigência alta com controle baixo · c) Exigência baixa com controle baixo · d) Exigência alta com controle alto
**Correta:** b
*Feedback:* "Muita exigência sem margem de decisão é desgaste puro. Dar autonomia documentada é medida de prevenção, não gentileza."

**4. Trabalhador que recebe ordem do supervisor para acelerar e da qualidade para refazer deve:**
a) Escolher a ordem de quem grita mais alto · b) Fazer as duas coisas ao mesmo tempo · c) Seguir a regra de prioridade definida pela empresa, prevalecendo a segurança quando houver risco grave e iminente · d) Parar de trabalhar até alguém decidir
**Correta:** c
*Feedback:* "Conflito de ordens se resolve com responsável único e regra escrita. A NR-01 trata do direito de recusa diante de risco grave e iminente."

**5. Qual é uma medida organizacional escrita de forma verificável?**
a) "Conscientizar a equipe sobre a importância das pausas" · b) "Reduzir a meta horária do setor de embalagem de 120 para 100 peças, responsável gerência de produção, prazo 60 dias" · c) "Melhorar o clima organizacional" · d) "Orientar os trabalhadores a se cuidarem melhor"
**Correta:** b
*Feedback:* "Medida com número, responsável, prazo e forma de verificação é o que sustenta o plano de ação. O resto é intenção."

---

---

# MÓDULO 4 — Riscos psicossociais e saúde mental
**Base:** NR-01, itens 1.5.3.2.1 (condições de trabalho nos termos da NR-17, incluindo fatores de risco psicossociais), 1.4.1.1 (regras de conduta, canal de denúncias com anonimato e capacitação a cada 12 meses) e 1.5.3.3; NR-17, itens 17.3.1 e 17.4; NR-05, item 5.7.2 "h"; Guia de Fatores de Riscos Psicossociais Relacionados ao Trabalho (MTE)
**Objetivo:** ao final, o trabalhador identifica os fatores de risco psicossociais no próprio ambiente, reconhece sinais em si e no colega, sabe a quem recorrer e entende que isso é risco ocupacional, não fraqueza.
**Carga:** 14:55 · 36 telas · quiz de 6 questões
**Nota de produção:** a narração deste módulo deve ser revisada por profissional de saúde com registro (ver `certificado.md`, seção 3). O curso informa e encaminha; não diagnostica.


## Tela 4.1 — Risco psicossocial · parte 1: o risco nasce da organização · 0:31
**Narração (voz):**
"Risco psicossocial é o risco que nasce da forma como o trabalho é organizado e das relações que acontecem dentro dele. Não é o que a pessoa é; é o que o trabalho faz com ela. A lista é curta e reconhecível: carga e ritmo insustentáveis, jornada longa, falta de controle sobre o próprio trabalho, falta de clareza de função, reconhecimento inexistente, relações deterioradas, exposição a assédio e a violência, e insegurança sobre o futuro."

**Imagem (IA):** organograma simplificado de uma empresa desenhado em quadro de vidro, com oito marcadores vetoriais coloridos sobre os pontos de risco; ao lado, uma trabalhadora em pé observando o quadro.
**Animação:** os oito marcadores acendem em sequência; o contorno migra da figura da pessoa para a estrutura da organização.
**Cena:** esquerda · texto em 0:15
**Texto na tela:** "O risco está na organização do trabalho, não na pessoa."
**Acessibilidade:** os oito fatores em lista de texto.

## Tela 4.2 — Risco psicossocial · parte 2: a lei mudou · 0:23
**Narração (voz):**
"Repare que nenhum item dessa lista mora dentro da cabeça do trabalhador — todos moram na organização. Por isso a lei mudou: a Portaria mil quatrocentos e dezenove, de dois mil e vinte e quatro, incluiu expressamente os fatores de risco psicossociais no gerenciamento de riscos ocupacionais, com vigência em vinte e seis de maio de dois mil e vinte e seis."

**Imagem (IA):** mesa do técnico de segurança no canteiro de obra, documento oficial em pasta, carimbo e dois capacetes ao lado; segundo documento com marcadores coloridos.
**Animação:** um marcador vetorial percorre o documento e destaca o trecho; a data aparece como selo gráfico, sem texto legível.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Fatores psicossociais entraram no gerenciamento de riscos."
**Acessibilidade:** legenda; a referência da portaria em texto.

## Tela 4.3 — Risco psicossocial · parte 3: entrou no inventário de riscos · 0:19
**Narração (voz):**
"E a leitura que o Ministério do Trabalho faz é que a avaliação preliminar de ergonomia, a AEP, é a via de identificação. Ou seja: isso entrou no inventário de riscos, com medida e prazo, igual ao ruído e ao peso. O que era conversa de corredor virou item de documento."

**Imagem (IA):** inventário de riscos aberto sobre bancada, com linhas em branco e colunas marcadas; ao lado, medidor de ruído e uma balança de plataforma pequena, mostrando o mesmo peso documental.
**Animação:** as linhas do inventário se preenchem com marcadores vetoriais; os três objetos se alinham na mesma fileira.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Com medida e prazo, igual ao ruído e ao peso."
**Acessibilidade:** o caminho AEP → inventário em texto.

## Tela 4.4 — O que não é · parte 1: não é frescura nem perfil · 0:25
**Narração (voz):**
"Vamos tirar três equívocos do caminho. Primeiro: risco psicossocial não é frescura, nem falta de resiliência. Quem diz que ali todo mundo é estressado, que é o perfil da equipe, está descrevendo um sintoma coletivo e chamando de personalidade. Quando oito pessoas do mesmo setor adoecem do mesmo jeito, a causa não está em oito cabeças — está no setor."

**Imagem (IA):** canteiro de obra: oito trabalhadores de capacete em fila na frente do ambulatório do canteiro; estrutura de concreto ao fundo.
**Animação:** um marcador vetorial se repete sobre cada pessoa e depois se agrupa sobre o setor ao fundo.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Oito pessoas, um setor: a causa está no setor."
**Acessibilidade:** legenda; a ideia do sintoma coletivo em texto.

## Tela 4.5 — O que não é · parte 2: não é clima, não é só RH · 0:18
**Narração (voz):**
"Segundo: não é clima organizacional. Clima é percepção; risco é perigo com medida de controle e prazo. Terceiro: não é assunto de RH apenas. É do gerenciamento de riscos, com o mesmo peso do risco químico e do risco de queda."

**Imagem (IA):** mesa do canteiro com três pranchetas (gráfico de humor, inventário de riscos e símbolo químico à mão); técnico de segurança apontando a do meio.
**Animação:** a prancheta do meio ganha contorno vetorial e passa à frente das outras duas.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Não é clima. Não é só RH."
**Acessibilidade:** os três equívocos em texto.

## Tela 4.6 — O que não é · parte 3: canal anônimo e capacitação anual · 0:22
**Narração (voz):**
"E existe um detalhe que muda a conversa dentro da empresa: a norma exige que o empregador adote regras de conduta sobre assédio e violência, disponibilize canal de denúncias com garantia de anonimato e faça capacitação sobre o tema pelo menos a cada doze meses. Quem não tem isso não está só mal organizado — está fora da norma."

**Imagem (IA):** mural do canteiro com três cartões coloridos sem texto e urna de denúncia sobre suporte; ao fundo, tenda de treinamento com cadeiras de plástico.
**Animação:** os três itens recebem marca de verificação vetorial em sequência.
**Cena:** afasta · texto em 0:13
**Texto na tela:** "Regras de conduta · canal anônimo · capacitação anual."
**Acessibilidade:** os três requisitos em texto.

## Tela 4.7 — Cobrança e abuso · parte 1: a linha é o método · 0:27
**Narração (voz):**
"Existe uma linha entre cobrança e pressão psicológica, e a linha não é o tom de voz: é o método. Cobrança saudável fala de meta, de prazo e de recurso. Pressão abusiva fala da pessoa: ameaça o emprego, humilha na frente da equipe, cria meta impossível de propósito, muda a regra depois do resultado, cobra resposta fora do horário, expõe erro individual em grupo."

**Imagem (IA):** dois quadros lado a lado na mesma parede de setor: à esquerda, supervisor apontando gráfico de meta para a equipe reunida; à direita, supervisor apontando o dedo para um trabalhador na frente do grupo.
**Animação:** uma linha vetorial separa os dois quadros; marcadores acendem sobre cada conduta abusiva no segundo quadro.
**Cena:** direita · texto em 0:16
**Texto na tela:** "Cobrança fala de meta. Abuso fala da pessoa."
**Acessibilidade:** a lista de condutas abusivas em texto.

## Tela 4.8 — Cobrança e abuso · parte 2: medo aumenta erro · 0:15
**Narração (voz):**
"O efeito é sempre o mesmo: a pessoa perde a segurança de que o esforço leva a algum lugar, e passa a trabalhar com medo. Medo não aumenta produtividade; aumenta erro, aumenta esconder falha e aumenta adoecimento."

**Imagem (IA):** trabalhador sozinho no posto, ombros tensos, olhando de lado para o supervisor que passa ao fundo; peça na bancada com defeito pequeno e visível.
**Animação:** um marcador vetorial de alerta aparece sobre o defeito e outro sobre o ombro tenso.
**Cena:** aproxima · texto em 0:10
**Texto na tela:** "Medo não aumenta produtividade."
**Acessibilidade:** legenda; os três efeitos em texto.

## Tela 4.9 — Cobrança e abuso · parte 3: medidas de organização · 0:34
**Narração (voz):**
"E aqui vale um ponto que muita liderança desconhece: a norma não trata disso como questão de estilo de chefe. Com risco psicossocial no gerenciamento, cobrança abusiva é perigo identificado, e a medida de controle é de organização: meta factível e comunicada por escrito, feedback individual em local reservado, proibição de exposição pública de erro e regra clara de horário de contato. Se você vive isso, registre o fato, a data e a testemunha — não opinião sobre a pessoa."

**Imagem (IA):** container do encarregado no canteiro: duas cadeiras, conversa individual entre encarregado e trabalhadora; pela porta aberta, o quadro de metas da obra.
**Animação:** quatro marcadores vetoriais aparecem em sequência ao lado da cena, representando as quatro medidas.
**Cena:** esquerda · texto em 0:15
**Texto na tela:** "Meta factível · feedback reservado · sem exposição pública."
**Acessibilidade:** as quatro medidas em texto.

## Tela 4.10 — Assédio moral · parte 1: o padrão, não o episódio · 0:19
**Narração (voz):**
"Assédio moral não é uma discussão ruim. É a exposição repetida e prolongada a situações humilhantes no trabalho, com alguém em posição de poder ou com o grupo contra uma pessoa. O que caracteriza é o padrão: insistência, intenção de desestabilizar e prejuízo à dignidade."

**Imagem (IA):** parede do canteiro com calendário grande marcado à mão; trabalhadora de capacete diante dele; mesa do refeitório de obra vazia ao fundo.
**Animação:** as marcas do calendário se acumulam em sequência, mostrando repetição no tempo.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Padrão repetido, não episódio isolado."
**Acessibilidade:** os três elementos que caracterizam em texto.

## Tela 4.11 — Assédio moral · parte 2: como aparece na prática · 0:31
**Narração (voz):**
"Na prática aparece assim: crítica em público de forma recorrente, isolamento da pessoa das tarefas e da informação, retirada de atribuições sem explicação, meta que só ela recebe, apelido e piada que não param, controle excessivo do tempo e do banheiro, e ameaça velada de demissão a cada erro. Repare no efeito: a pessoa começa a duvidar da própria competência. É exatamente isso que o assédio faz — ele transfere a culpa para a vítima."

**Imagem (IA):** quatro recortes no canteiro: trabalhadora isolada na mesa do refeitório, capacete e crachá sobre a mesa, celular com expressão apreensiva, quadro do container com ímãs coloridos.
**Animação:** os quatro recortes entram em sequência com contorno vetorial; ao final, um marcador de dúvida aparece sobre a figura da trabalhadora.
**Cena:** afasta · texto em 0:16
**Texto na tela:** "O assédio transfere a culpa para a vítima."
**Acessibilidade:** as sete condutas em lista de texto.

## Tela 4.12 — Assédio moral · parte 3: os três passos do registro · 0:26
**Narração (voz):**
"Se está acontecendo com você ou com um colega, três passos: registre o que aconteceu com data, hora, local e quem estava presente; guarde mensagens e documentos a que você tem acesso legal; e procure o canal de denúncia. A empresa é obrigada a ter regras de conduta e canal com anonimato. Denunciar assédio é direito, e retaliação a quem denuncia é proibida."

**Imagem (IA):** vestiário de canteiro: trabalhadora de colete anotando em caderno pequeno, celular com conversa aberta; ao fundo, urna de denúncia no corredor do canteiro.
**Animação:** três marcadores vetoriais numerados aparecem sobre caderno, celular e urna.
**Cena:** direita · texto em 0:14
**Texto na tela:** "Registrar · guardar · denunciar. Retaliação é proibida."
**Acessibilidade:** os três passos em texto numerado.

## Tela 4.13 — Assédio sexual · parte 1: não depende de hierarquia · 0:34
**Narração (voz):**
"Assédio sexual é constrangimento com conotação sexual, por palavra, gesto ou contato, sem consentimento — e não depende de hierarquia: pode vir do colega, do chefe, do visitante, do prestador de serviço ou do motorista que entrega. A lei não pede prova de resistência; pede que o fato seja relatado. E aqui é importante ser direto: a vítima nunca é responsável pelo que aconteceu, independentemente de roupa, horário, local ou histórico."

**Imagem (IA):** corredor do canteiro: trabalhadora de colete com expressão firme e capacete na mão; ao fundo, três silhuetas genéricas — colega, encarregado e visitante.
**Animação:** a câmera vetorial percorre as três silhuetas e retorna à trabalhadora, com contorno de proteção ao redor dela.
**Cena:** aproxima · texto em 0:16
**Texto na tela:** "A vítima nunca é responsável."
**Acessibilidade:** legenda destacada; a definição em texto.

## Tela 4.14 — Assédio sexual · parte 2: o fluxo que protege · 0:13
**Narração (voz):**
"A empresa tem que ter canal com anonimato e um fluxo que não exponha a pessoa; a denúncia tem que ser apurada com sigilo, e a pessoa protegida de retaliação e de novo contato com o agressor durante a apuração."

**Imagem (IA):** sala de apuração no container do canteiro: mesa, duas cadeiras, porta com vidro e pictograma de sigilo colado; capacetes no chão.
**Animação:** um marcador vetorial de sigilo aparece sobre o documento; o corredor do lado de fora fica desfocado.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Anonimato, sigilo e proteção contra retaliação."
**Acessibilidade:** os três requisitos do fluxo em texto.

## Tela 4.15 — Assédio sexual · parte 3: violência de terceiros também · 0:38
**Narração (voz):**
"Existe ainda outro tipo de violência que a norma alcança: a violência de terceiros. Quem trabalha na portaria, no recebimento, na balança, na expedição, no atendimento a motoristas, na ligação e no corte de energia, em cima da obra ou dentro do galpão, sofre agressão verbal e física como parte do trabalho — e isso é risco ocupacional, não ossos do ofício. Agressão sofrida no trabalho tem que ser registrada, investigada e gerar medida: layout, barreira física, botão de pânico, dupla de atendimento, treinamento de desescalada."

**Imagem (IA):** portaria de balança na expedição, com guichê de vidro, atendente e botão de pânico sob a bancada; dupla de atendimento ao lado; caminhão parado sobre a balança e motorista gesticulando do lado de fora, sem agressão física; cancela e docas ao fundo.
**Animação:** cinco marcadores vetoriais aparecem sobre as medidas de controle, um a um.
**Cena:** esquerda · texto em 0:16
**Texto na tela:** "Violência de terceiros é risco ocupacional."
**Acessibilidade:** as cinco medidas em texto.

## Tela 4.16 — Jornada exaustiva · parte 1: o dia que não termina · 0:22
**Narração (voz):**
"Jornada exaustiva não é só hora extra no papel; é o dia que não termina. É responder mensagem do grupo às dez da noite, é ser chamado no dia de descanso, é o turno de doze horas que vira quatorze, é o regime embarcado que emenda dias sem folga, é a escala que muda sem aviso. O corpo precisa de tempo para recuperar — e recuperação interrompida não conta."

**Imagem (IA):** trabalhador em casa à noite, celular iluminando o rosto sobre a mesa da cozinha; relógio de parede marcando tarde da noite; ao lado, o mesmo celular sobre a mesa com tela apagada.
**Animação:** as notificações se acumulam na primeira cena; na segunda, um ícone vetorial de silêncio aparece sobre o aparelho.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Recuperação interrompida não conta."
**Acessibilidade:** os quatro exemplos de jornada longa em texto.

## Tela 4.17 — Jornada exaustiva · parte 2: a conta do corpo · 0:15
**Narração (voz):**
"Some a isso o trabalho noturno e a dupla jornada de quem ainda cuida da casa, e a conta não fecha: sono curto, alimentação irregular, irritabilidade, queda de atenção e mais erro nas horas finais do turno."

**Imagem (IA):** cozinha doméstica à noite com uma pessoa lavando louça e outra dormindo no sofá; ao lado, a mesma pessoa no posto de trabalho com olhar cansado, no fim do turno.
**Animação:** quatro marcadores vetoriais aparecem em sequência sobre a cena: sono, alimentação, irritação, atenção.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Dupla jornada: a conta não fecha."
**Acessibilidade:** os efeitos descritos em texto.

## Tela 4.18 — Jornada exaustiva · parte 3: medidas organizacionais · 0:25
**Narração (voz):**
"As medidas são organizacionais: escala com antecedência, respeito ao intervalo entre turnos, limite efetivo de hora extra, regra escrita sobre contato fora do horário, e definição de quem pode ser acionado em emergência. Se o setor depende de alguém disponível vinte e quatro horas, isso é dimensionamento insuficiente — não é dedicação do empregado."

**Imagem (IA):** quadro de escalas na parede do setor com faixas coloridas e horários marcados sem texto legível; gestor e trabalhador ajustando as faixas juntos.
**Animação:** as faixas se reorganizam mostrando o intervalo entre turnos; um marcador destaca o bloco de descanso.
**Cena:** afasta · texto em 0:15
**Texto na tela:** "Escala com antecedência e descanso entre turnos."
**Acessibilidade:** as cinco medidas em texto.

## Tela 4.19 — Burnout · parte 1: as três marcas · 0:21
**Narração (voz):**
"Burnout, ou esgotamento profissional, tem três marcas: exaustão profunda que não melhora com descanso, distanciamento afetivo do trabalho — aquela sensação de fazer no automático, sem sentir nada — e queda de eficácia, quando a pessoa sente que não entrega mais nada, mesmo se esforçando."

**Imagem (IA):** vestiário de canteiro, trabalhador sentado no banco com capacete e luvas ao lado, ombros caídos, sem dramatização.
**Animação:** três marcadores vetoriais aparecem em sequência, um para cada marca.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Exaustão · distanciamento · queda de eficácia"
**Acessibilidade:** as três marcas em texto.

## Tela 4.20 — Burnout · parte 2: desgaste sem recuperação · 0:23
**Narração (voz):**
"É um fenômeno ligado ao trabalho, reconhecido pela Organização Mundial da Saúde como fenômeno ocupacional, e aparece com mais força em ambientes de exigência alta, reconhecimento baixo e pouco controle. Preste atenção nisso: burnout não é preguiça e não é falta de vontade; é o resultado de desgaste prolongado sem recuperação."

**Imagem (IA):** três ambientes do mesmo setor em sequência: esteira acelerada, mural de reconhecimento vazio e botão de decisão bloqueado; trabalhador ao fundo observando.
**Animação:** os três recortes recebem contorno vetorial, um por fator de risco.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Exigência alta · reconhecimento baixo · pouco controle."
**Acessibilidade:** legenda; os três fatores em texto.

## Tela 4.21 — Burnout · parte 3: reconhecer cedo e procurar ajuda · 0:36
**Narração (voz):**
"O curso não vai te diagnosticar — ninguém aqui faz isso, e é importante que fique claro: diagnóstico é ato de profissional de saúde. O que você pode fazer é reconhecer o padrão cedo: cansaço que não passa no fim de semana, cinismo com o trabalho, sensação de incompetência, insônia, uso de mais medicação que o habitual — e procurar ajuda pelo caminho certo: médico do trabalho, serviço de saúde da empresa, profissional de saúde de confiança. Quanto mais cedo, mais simples."

**Imagem (IA):** ambulatório do canteiro, sala reservada: trabalhador conversando com profissional de saúde de jaleco, prontuário fechado na mesa e capacete no chão.
**Animação:** ícone vetorial de encaminhamento aparece sobre a porta da sala; a expressão do trabalhador relaxa discretamente.
**Cena:** afasta · texto em 0:16
**Texto na tela:** "Diagnóstico é ato de profissional de saúde."
**Acessibilidade:** os sinais e o caminho de ajuda em texto.

## Tela 4.22 — Ansiedade e depressão · parte 1: os sinais de alerta · 0:23
**Narração (voz):**
"Ansiedade e depressão são condições de saúde, e o trabalho pode ser parte da causa, parte do agravamento ou parte da solução. Sinais que merecem atenção: preocupação constante que atrapalha o sono, coração acelerado antes de entrar no turno, medo desproporcional de errar, evitação de tarefas que antes eram simples."

**Imagem (IA):** trabalhador do lado de fora do portão da empresa pela manhã, mão no peito, respiração curta; ao fundo, o turno começando.
**Animação:** quatro marcadores vetoriais aparecem em sequência sobre a cena.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Sinais merecem atenção — e não julgamento."
**Acessibilidade:** os quatro sinais em texto.

## Tela 4.23 — Ansiedade e depressão · parte 2: sinal se observa · 0:27
**Narração (voz):**
"Do outro lado: tristeza persistente, perda de interesse, isolamento, alteração de apetite e de sono, sentimento de inutilidade. Repare que eu estou falando de sinais, não de diagnóstico — e essa diferença é o coração desta tela. Ninguém aqui, nem o colega, nem o supervisor, nem o técnico de segurança, está autorizado a dizer isso é depressão."

**Imagem (IA):** vestiário de canteiro: trabalhador sozinho no banco com a marmita fechada e o capacete no chão; grupo de colegas na porta ao fundo, sem interação.
**Animação:** um marcador vetorial percorre os cinco sinais; ao final, um selo vetorial de proibição aparece sobre a palavra diagnóstico (sem texto legível).
**Cena:** direita · texto em 0:12
**Texto na tela:** "Sinal se observa. Diagnóstico não se faz aqui."
**Acessibilidade:** os cinco sinais em texto.

## Tela 4.24 — Ansiedade e depressão · parte 3: acolher e encaminhar · 0:33
**Narração (voz):**
"O que se faz é diferente e mais simples: observar a mudança em relação ao jeito habitual da pessoa, oferecer conversa sem julgamento, e encaminhar para quem tem competência — serviço de saúde, médico do trabalho, profissional de saúde, e o canal de acolhimento da empresa. E vale dizer com clareza: procurar ajuda não fragiliza ninguém profissionalmente. Adoecimento mental tem o mesmo peso de uma lesão de coluna, e a empresa tem obrigação de tratar os dois como risco ocupacional."

**Imagem (IA):** dois trabalhadores conversando em área de descanso, postura aberta e sem plateia; ao lado, a mesma pessoa em consulta com profissional de saúde; ao fundo, prancha de avaliação ergonômica aberta.
**Animação:** a cena transita da conversa para a consulta e depois para a prancha, com marcadores vetoriais de encaminhamento.
**Cena:** afasta · texto em 0:15
**Texto na tela:** "Mesmo peso de uma lesão de coluna."
**Acessibilidade:** o caminho de encaminhamento em texto.

## Tela 4.25 — Sinais no colega · parte 1: o que mudou · 0:20
**Narração (voz):**
"Perceber o colega não é vigiar. É reparar no que mudou: quem sempre conversava agora come sozinho; quem era pontual começou a atrasar; quem entregava bem passou a errar; quem era calmo está explosivo; a pessoa que sumiu do grupo; quem voltou de atestado e ninguém perguntou como está."

**Imagem (IA):** refeitório do canteiro: um trabalhador de capacete comendo sozinho numa mesa comprida; grupo habitual em outra mesa ao fundo.
**Animação:** seis marcadores vetoriais aparecem sobre os pontos de mudança de comportamento.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Perceber não é vigiar."
**Acessibilidade:** os seis sinais de mudança em texto.

## Tela 4.26 — Sinais no colega · parte 2: como chegar · 0:27
**Narração (voz):**
"Diante disso, o que funciona é curto e humano: chegar em particular, sem plateia, e fazer uma pergunta aberta e concreta — notei que você não tem almoçado com a gente, tá tudo bem? Escutar sem interromper, sem comparar com a própria história, sem minimizar. Não prometa sigilo absoluto, porque você não pode garantir: diga o que você vai fazer com aquela informação."

**Imagem (IA):** dois trabalhadores em área de descanso com cadeiras próximas, um falando e o outro escutando com atenção; ninguém mais por perto.
**Animação:** um balão vetorial vazio aparece sobre a conversa (sem texto legível) e depois um ícone de escuta.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Perguntar, escutar, sem minimizar."
**Acessibilidade:** as orientações de abordagem em texto.

## Tela 4.27 — Sinais no colega · parte 3: acolher e encaminhar · 0:25
**Narração (voz):**
"E a parte mais importante: não tente resolver o que não é seu. Seu papel é acolher e encaminhar — serviço de saúde, médico do trabalho, canal de acolhimento. Se houver qualquer sinal de risco à vida, isso deixa de ser conversa de corredor e vira emergência: procure ajuda imediatamente, não deixe a pessoa sozinha e acione o serviço de emergência."

**Imagem (IA):** canteiro de obra: trabalhador acompanhando o colega até a porta do ambulatório do canteiro, mão no ombro de forma discreta.
**Animação:** uma linha vetorial liga a área de descanso ao ambulatório; ao final, um ícone de emergência acende.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Acolher e encaminhar. Risco à vida é emergência."
**Acessibilidade:** os contatos e o alerta de emergência em texto.

## Tela 4.28 — Sinais em você · parte 1: as seis perguntas · 0:23
**Narração (voz):**
"É mais difícil olhar para si, então vamos por perguntas. Você dorme e acorda cansado? Você sente aperto ou medo no domingo à noite? Você deixou de fazer coisas que gostava? Você está mais irritado no trabalho do que no resto da vida? Você bebe ou toma remédio para conseguir dar conta do dia? Você tem faltado mais?"

**Imagem (IA):** alojamento do canteiro pela manhã: trabalhador na beira do beliche com o celular do despertador; ao lado, o mesmo trabalhador no galpão com olhar cansado.
**Animação:** seis marcadores vetoriais numerados aparecem em sequência, um para cada pergunta.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Seis perguntas para você mesmo."
**Acessibilidade:** as seis perguntas em lista de texto.

## Tela 4.29 — Sinais em você · parte 2: duas respostas já bastam · 0:18
**Narração (voz):**
"Se você respondeu sim a duas ou mais, isso não é diagnóstico — é um sinal de que vale procurar ajuda. E aqui vão três coisas práticas. Primeira: use o canal de acolhimento ou procure o serviço de saúde; não é preciso estar no limite para isso valer."

**Imagem (IA):** ambulatório do canteiro: trabalhador sentado na sala de espera com as mãos no colo, capacete no chão; porta do atendimento entreaberta.
**Animação:** dois marcadores de resposta se acendem sobre a cena e uma seta vetorial aponta a porta do consultório.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Duas respostas sim já bastam para procurar ajuda."
**Acessibilidade:** legenda; o critério das duas respostas em texto.

## Tela 4.30 — Sinais em você · parte 3: registro e questionário · 0:27
**Narração (voz):**
"Segunda: registre o que está acontecendo no trabalho — qual tarefa, qual turno, qual situação — porque isso vira informação para a avaliação do posto. Terceira: se o seu setor tem o questionário de riscos psicossociais, responda com sinceridade; ele é anônimo e é o instrumento que transforma sofrimento em medida de prevenção. Ninguém precisa aguentar até quebrar para merecer cuidado."

**Imagem (IA):** mesa com prancheta e anotações à mão, questionário em papel com caixas de marcação e uma urna fechada ao lado; trabalhadora preenchendo em pé no setor.
**Animação:** três ícones vetoriais aparecem em sequência: canal, registro e questionário.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Registro vira informação para a avaliação."
**Acessibilidade:** as três orientações em texto.

## Tela 4.31 — Canais · parte 1: canal de denúncia · 0:22
**Narração (voz):**
"A empresa é obrigada a ter regras de conduta sobre assédio e violência e a disponibilizar canal de denúncias com garantia de anonimato — isso está na norma, no item um ponto quatro ponto um ponto um. O canal precisa funcionar assim: registro por escrito, com número de protocolo, e apuração com sigilo por pessoas treinadas."

**Imagem (IA):** paredão do canteiro com cartão liso de canal de denúncia e urna; trabalhadora de colete fotografando o cartão com o celular.
**Animação:** um contorno vetorial destaca o cartão; um ícone de protocolo aparece sobre a urna.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Canal anônimo com protocolo."
**Acessibilidade:** os requisitos do canal em texto.

## Tela 4.32 — Canais · parte 2: o que faz o canal funcionar · 0:17
**Narração (voz):**
"Além disso: separação entre quem denuncia e quem é denunciado; proibição expressa de retaliação; e resposta para quem denunciou, mesmo que seja arquivado. Canal que não dá retorno é pior do que não ter canal, porque destrói a confiança."

**Imagem (IA):** sala do SESMT no container do canteiro: mesa com dois conjuntos de documentos separados por uma pasta, envelope lacrado e telefone; porta fechada.
**Animação:** os três requisitos recebem marcadores vetoriais de verificação.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Canal que não dá retorno destrói a confiança."
**Acessibilidade:** os três requisitos em texto.

## Tela 4.33 — Canais · parte 3: acolhimento, CAPS e CVV · 0:39
**Narração (voz):**
"Além do canal de denúncia, a empresa precisa de canal de acolhimento para sofrimento mental: serviço de saúde próprio ou contratado, médico do trabalho, profissional de saúde, programa de apoio ao empregado quando houver, e o SESMT e a CIPA como porta de entrada. E existe a rede pública: as unidades básicas de saúde e os Centros de Atenção Psicossocial, os CAPS. Para acolhimento imediato, vinte e quatro horas, o Centro de Valorização da Vida atende no número cento e oitenta e oito. Guarde esses caminhos: eles não são favores, são direito."

**Imagem (IA):** mural do canteiro com três cartões coloridos sem texto (empresa, rede pública e telefone) e telefone fixo na mesa; trabalhadora de colete apontando o terceiro cartão.
**Animação:** os três cartões recebem destaque vetorial em sequência; o ícone de telefone pulsa no último.
**Cena:** esquerda · texto em 0:16
**Texto na tela:** "Acolhimento · CAPS · CVV 188"
**Acessibilidade:** todos os canais em texto, com destaque para o 188.

## Tela 4.34 — Fechamento · parte 1: inventário e plano · 0:28
**Narração (voz):**
"Fechando o módulo mais importante do curso, o que a empresa tem que ter — e que você pode cobrar com base em norma. Primeiro: os fatores psicossociais identificados e avaliados, dentro da AEP, com o resultado no inventário de riscos. Segundo: medidas de prevenção no plano de ação, com responsável e prazo — e medidas de organização do trabalho, não só palestra sobre bem-estar."

**Imagem (IA):** bancada com cinco cartões numerados sem texto legível; os dois primeiros em destaque: inventário de riscos aberto e plano de ação com colunas marcadas.
**Animação:** os dois primeiros cartões entram e recebem marca de verificação.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Inventário e plano de ação, com responsável e prazo."
**Acessibilidade:** os dois primeiros itens em texto.

## Tela 4.35 — Fechamento · parte 2: canal, capacitação e escuta · 0:26
**Narração (voz):**
"Terceiro: regras de conduta sobre assédio e violência, com canal anônimo funcionando de verdade. Quarto: capacitação sobre o tema pelo menos a cada doze meses. Quinto: escuta periódica da equipe, com devolutiva — pergunta-se, mostra-se o resultado e faz-se alguma coisa. Se algum desses cinco falta, existe uma lacuna documentável."

**Imagem (IA):** mesma bancada com os cinco cartões agora todos marcados; técnico de segurança e gestor revisando a fileira, prancheta na mão.
**Animação:** os três últimos cartões acendem; os cinco se alinham em fileira única.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Canal · capacitação · escuta com devolutiva."
**Acessibilidade:** os cinco itens em texto.

## Tela 4.36 — Fechamento · parte 3: risco se gerencia · 0:24
**Narração (voz):**
"E fica uma frase que resume o módulo inteiro: sofrimento no trabalho não é problema pessoal de quem sofre. É risco ocupacional — e risco ocupacional se gerencia, com método, registro e prazo. Se a empresa trata isso como questão de comportamento individual, o problema já está identificado: falta política, não falta resiliência."

**Imagem (IA):** gestor e técnico de segurança assinando plano de ação sobre bancada; ao lado, trabalhadora do setor ao fundo voltando ao posto com postura tranquila.
**Animação:** a assinatura é marcada com contorno vetorial; ao fundo, o setor aparece com ritmo mais calmo.
**Cena:** afasta · texto em 0:11
**Texto na tela:** "Sofrimento no trabalho é risco ocupacional."
**Acessibilidade:** a frase-resumo em texto na cartela.

### Quiz do Módulo 4

**1. Os fatores de risco psicossociais, depois da Portaria MTE nº 1.419/2024:**
a) Continuam sem previsão normativa · b) Entraram expressamente no gerenciamento de riscos ocupacionais, com a AEP da NR-17 como via de identificação · c) Dependem apenas do perfil psicológico do trabalhador · d) Aplicam-se somente a empresas com mais de mil empregados
**Correta:** b
*Feedback:* "Vigência em 26/05/2026. Identificar perigo, avaliar risco, definir medida e acompanhar — o mesmo ciclo dos outros riscos."

**2. Quando oito pessoas do mesmo setor adoecem do mesmo jeito, a leitura correta é:**
a) O perfil da equipe é frágil · b) Falta resiliência individual · c) O risco está na organização do trabalho daquele setor · d) É coincidência
**Correta:** c
*Feedback:* "Sintoma coletivo no mesmo setor aponta para a organização do trabalho, não para oito personalidades."

**3. O que caracteriza assédio moral é:**
a) Uma discussão isolada por divergência técnica · b) Padrão repetido e prolongado de exposição a situações humilhantes, com prejuízo à dignidade · c) Feedback negativo em particular · d) Cobrança de meta comunicada por escrito
**Correta:** b
*Feedback:* "O que caracteriza é o padrão: insistência, intenção de desestabilizar e prejuízo à dignidade. Feedback reservado é gestão, não assédio."

**4. Sobre o papel do colega diante de sinais de sofrimento mental:**
a) Diagnosticar para orientar o tratamento · b) Aconselhar a pessoa a não comentar com ninguém · c) Acolher, escutar sem julgar e encaminhar ao serviço de saúde ou canal de acolhimento · d) Resolver o problema do posto sozinho
**Correta:** c
*Feedback:* "Diagnóstico é ato de profissional de saúde. Ao colega cabe acolher e encaminhar — e, havendo risco à vida, acionar ajuda imediatamente."

**5. A norma exige que a empresa, sobre assédio e violência, tenha:**
a) Apenas uma palestra anual · b) Regras de conduta e canal de denúncias com garantia de anonimato, com capacitação ao menos a cada 12 meses · c) Um e-mail do RH · d) Nada, se não houver CIPA
**Correta:** b
*Feedback:* "NR-01, item 1.4.1.1: regras de conduta, canal com anonimato e capacitação anual. Vale para toda empresa, com ou sem CIPA."

**6. Diante de um relato de assédio, o fluxo correto inclui:**
a) Confronto entre as partes na frente da equipe · b) Registro com protocolo, apuração com sigilo, proteção contra retaliação e retorno a quem denunciou · c) Arquivamento sem registro para preservar a empresa · d) Transferência da vítima como única medida
**Correta:** b
*Feedback:* "Canal que não dá retorno é pior do que não ter canal. Sigilo, afastamento do risco e resposta são partes do fluxo."

---

---

# MÓDULO 5 — Avaliação Ergonômica Preliminar (AEP) na prática
**Base:** NR-17, itens 17.3.1, 17.3.1.1 (abordagens qualitativas, semiquantitativas e quantitativas), 17.3.1.2.1 (registro da AEP), 17.3.2 (hipóteses de AET), 17.3.3 (etapas da AET), 17.3.5 e 17.3.6 (inventário e plano de ação), 17.3.7 (relatório por 20 anos) e 17.3.8 (trabalhadores ouvidos); NR-01, itens 1.5.3.3 e 1.5.5.1.1
**Objetivo:** ao final, o trabalhador entende o que é a AEP, sabe o que a empresa precisa fazer, como participar da avaliação do próprio posto e quando o caso exige AET.
**Carga:** 13:03 · 31 telas · quiz de 6 questões
**Material de apoio:** `checklist-aep.md` (checklist de campo usado na prática do módulo 7)


## Tela 5.1 — AEP não é papelada · 1:00
**Narração (voz):**
"AEP é a sigla de avaliação preliminar de ergonomia, e o nome já diz o que ela é: uma primeira olhada, feita com método, antes ou durante a operação do posto, para descobrir onde o trabalho exige do corpo e da cabeça mais do que deveria. Ela não é laudo, não é documento de gaveta e não é opinião de quem nunca ficou no posto. A norma aceita três níveis de profundidade: abordagem qualitativa, quando basta observar e conversar; semiquantitativa, quando se aplica uma ferramenta padronizada de triagem; e quantitativa, quando é preciso medir de fato. O que define o nível é o risco e o requisito legal — não o tamanho da empresa nem a pressa do setor. E existe um detalhe que separa AEP de relatório bonito: o resultado tem que virar ação. Se a avaliação apontou risco e nada mudou no posto, não houve avaliação — houve arquivo."

**Imagem (IA):** técnica de segurança com checklist impresso ao lado de operadora no posto, apontando a bancada; ao lado, três ícones de profundidade (olho, régua, instrumento de medição).
**Animação:** os três ícones entram em sequência conforme a narração.
**Cena:** esquerda · texto em 0:25
**Texto na tela:** "Qualitativa · semiquantitativa · quantitativa"
**Acessibilidade:** os três níveis em texto.

## Tela 5.2 — Quando a AEP é obrigatória · parte 1: onde ela se aplica · 0:29
**Narração (voz):**
"A AEP é exigida para as situações de trabalho que, pela natureza e pelo conteúdo da atividade, demandam adaptação às características psicofisiológicas do trabalhador. Na prática, isso alcança praticamente todo posto em que alguém passa o turno. E vale também para as funções de apoio: almoxarifado, refeitório, portaria, balança, expedição, câmara fria, cabine de máquina e escritório técnico entram igual."

**Imagem (IA):** três planos contínuos do apoio do canteiro: almoxarifado com prateleiras de ferramentas, refeitório com mesa comprida e guarita da portaria com guichê de vidro; andaimes ao fundo.
**Animação:** um contorno vetorial percorre os três planos, marcando prateleiras, mesa do refeitório e o guichê da guarita.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Produção e escritório entram igual."
**Acessibilidade:** legenda; os dois ambientes em texto.

## Tela 5.3 — Quando a AEP é obrigatória · parte 2: os quatro gatilhos · 0:25
**Narração (voz):**
"E tem quatro gatilhos de revisão que a produção esquece — não são lista literal da norma, são a leitura de quando o posto mudou: posto novo, antes de começar a funcionar; mudança de tarefa ou de processo; máquina, ferramenta ou layout novo; e mudança na organização — meta nova, ritmo novo, efetivo reduzido, turno novo."

**Imagem (IA):** quatro cartões com ícones sobre bancada: bancada vazia recém-instalada, seta de processo redesenhada, máquina nova ainda com proteção, quadro de metas com marcador deslocado.
**Animação:** cada cartão recebe marca de verificação em sequência, conforme a narração.
**Cena:** esquerda · texto em 0:14
**Texto na tela:** "Posto novo · processo · máquina · meta"
**Acessibilidade:** os quatro gatilhos em texto.

## Tela 5.4 — Quando a AEP é obrigatória · parte 3: o adoecimento revisa · 0:20
**Narração (voz):**
"Além disso, a avaliação precisa ser revista quando aparece adoecimento: muita gente com dor no mesmo setor é indicador de que a avaliação não pegou o que devia. Se o seu setor mudou de processo, de meta ou de gente e ninguém olhou para a ergonomia, essa é uma lacuna que você pode apontar com o nome certo."

**Imagem (IA):** ambulatório do canteiro: três trabalhadores de capacete do mesmo setor na sala de espera; pela porta aberta, a estrutura da obra.
**Animação:** os três crachás recebem o mesmo contorno vetorial; uma linha liga a sala ao setor.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Dor repetida no mesmo setor revisa a avaliação."
**Acessibilidade:** o encadeamento em texto.

## Tela 5.5 — O que a AEP precisa responder · parte 1: tarefa real e perigos · 0:26
**Narração (voz):**
"Uma AEP bem feita responde a cinco perguntas. Primeira: qual é a tarefa real — não a descrita no procedimento, a que acontece no turno, com as improvisações que todo mundo conhece. Segunda: quais perigos existem nessa tarefa — peso, postura, repetição, força, vibração, ritmo, carga mental, organização."

**Imagem (IA):** mesma bancada em dois estados: procedimento na prancheta e, ao lado, a execução real com caixa de apoio improvisada e ferramenta apoiada no chão.
**Animação:** marcadores vetoriais aparecem sobre cada perigo identificado na cena real.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "A tarefa real, não a do procedimento."
**Acessibilidade:** os perigos listados em texto.

## Tela 5.6 — O que a AEP precisa responder · parte 2: exposição e nível · 0:20
**Narração (voz):**
"Terceira: quem está exposto e por quanto tempo — porque risco de dez minutos por dia não é o mesmo de oito horas. Quarta: qual é o nível do risco, mesmo que de forma qualitativa: baixo, moderado ou alto. Quinta: o que fazer, com que prazo e quem responde."

**Imagem (IA):** relógio de ponto grande ao lado da bancada, com faixa de tempo marcada à mão; escala simples de três faixas de cor na parede (verde, amarela, vermelha), sem texto.
**Animação:** a faixa de tempo avança no relógio; as três faixas da escala acendem em sequência.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Exposição · nível do risco · ação."
**Acessibilidade:** legenda; os três níveis em texto.

## Tela 5.7 — O que a AEP precisa responder · parte 3: ouvir é fonte de dado · 0:22
**Narração (voz):**
"Repare que as três primeiras perguntas só têm resposta honesta com quem executa o trabalho do lado de quem avalia. É por isso que a norma exige que os empregados sejam ouvidos na AEP e na AET. Isso não é consulta formal de fim de processo: é fonte de dado. Sem a fala de quem faz, a avaliação descreve um posto que não existe."

**Imagem (IA):** operadora e técnica de segurança lado a lado diante da bancada, a operadora mostrando com a mão o gesto que faz; prancheta aberta nas mãos da técnica.
**Animação:** o gesto da operadora é traçado em contorno vetorial e copiado para a prancheta.
**Cena:** afasta · texto em 0:13
**Texto na tela:** "Sem a fala de quem faz, o posto é inventado."
**Acessibilidade:** a exigência normativa de escuta em texto.

## Tela 5.8 — Quem participa · parte 1: o grupo da avaliação · 0:36
**Narração (voz):**
"Quem participa de uma AEP? Primeiro, quem executa a tarefa: é a fonte primária. Segundo, quem responde pela área — encarregado, supervisor —, porque explica o processo e assume o prazo da medida. Terceiro, a segurança do trabalho, que conduz o método. Quarto, a CIPA, quando existe, porque ela tem assento na identificação de perigos e no acompanhamento. E, quando o assunto é saúde mental, também o pessoal do PCMSO e o profissional de saúde."

**Imagem (IA):** quatro pessoas ao redor do posto: operadora, encarregado, técnica de segurança e cipeiro com crachá; prancheta compartilhada sobre a bancada.
**Animação:** cada pessoa é destacada com contorno vetorial conforme a narração; a prancheta gira para o grupo.
**Cena:** afasta · texto em 0:14
**Texto na tela:** "Quem faz · quem responde · quem conduz · quem fiscaliza"
**Acessibilidade:** os participantes em texto.

## Tela 5.9 — Quem participa · parte 2: não precisa ser especialista · 0:19
**Narração (voz):**
"Ninguém precisa ser especialista para participar: o trabalhador contribui descrevendo o que faz e o que incomoda, mostrando o gesto, o peso, o tempo. Aliás, esse é o ponto — quem avalia precisa ouvir e depois mostrar o que anotou, para a pessoa confirmar ou corrigir."

**Imagem (IA):** operadora apontando o próprio ombro e a altura da bancada enquanto a técnica anota na prancheta; sem plateia, gesto simples.
**Animação:** três marcadores vetoriais aparecem sobre gesto, peso e tempo.
**Cena:** aproxima · texto em 0:10
**Texto na tela:** "Descrever o que faz e o que incomoda."
**Acessibilidade:** legenda; os três tipos de contribuição em texto.

## Tela 5.10 — Quem participa · parte 3: devolver o registro · 0:13
**Narração (voz):**
"Avaliação que o trabalhador nunca viu o resultado não tem valor: se ele discorda do registro e a empresa não sabe, a medida nasce errada. Devolver o registro é parte do método, não cortesia."

**Imagem (IA):** técnica e operadora lendo juntas a ficha preenchida sobre a bancada; a operadora aponta um trecho e a técnica corrige com a caneta.
**Animação:** o trecho apontado ganha contorno vetorial e uma correção é marcada à mão.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Devolver o registro é método, não cortesia."
**Acessibilidade:** legenda; a ideia em texto.

## Tela 5.11 — A visita ao posto · parte 1: no turno real · 0:16
**Narração (voz):**
"Observar não é passar olhando. Vá no turno real, na condição real — não no dia da visita, com o setor arrumado e o processo rodando devagar. Chegue e fique tempo suficiente para ver um ciclo completo e a repetição dele."

**Imagem (IA):** galpão em plena produção, com ritmo normal e peças na esteira; técnica de segurança chegando pela porta lateral com prancheta, sem alarde.
**Animação:** um ciclo completo é marcado em contorno vetorial e repetido três vezes na esteira.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Turno real, condição real."
**Acessibilidade:** legenda; o critério do ciclo completo em texto.

## Tela 5.12 — A visita ao posto · parte 2: a ordem do olhar · 0:28
**Narração (voz):**
"Olhe nesta ordem: a tarefa, o que a pessoa faz; o posto, altura, alcance, ferramenta; o ambiente, luz, ruído, calor, piso; e a organização, ritmo, pausa, meta, quem dá ordem. Depois olhe o corpo: onde ela se inclina, o que ela segura, qual articulação fica parada, onde ela apoia o peso."

**Imagem (IA):** mesma cena do posto com camadas sobrepostas discretas: bancada e ferramenta, luminária e piso, quadro de metas ao fundo; operadora em execução.
**Animação:** cinco camadas vetoriais entram em sequência, uma por elemento observado.
**Cena:** esquerda · texto em 0:13
**Texto na tela:** "Tarefa · posto · ambiente · organização · corpo"
**Acessibilidade:** a ordem do olhar em texto.

## Tela 5.13 — A visita ao posto · parte 3: as três perguntas · 0:26
**Narração (voz):**
"E faça três perguntas simples, sempre: o que mais incomoda nesse posto? tem dia que dói, onde? e o que você mudaria se pudesse? Grave a resposta ou anote na hora, com a palavra dela. Foto ajuda, mas foto sozinha mente: ela congela um instante e esconde a repetição. Por isso o registro tem que juntar imagem, medida e fala."

**Imagem (IA):** técnica de segurança anotando na prancheta enquanto a operadora fala, apontando a bancada; câmera fotográfica apoiada sobre a mesa ao lado.
**Animação:** as três perguntas aparecem como balões vetoriais vazios; ao final, os três elementos (foto, medida, fala) se alinham.
**Cena:** direita · texto em 0:14
**Texto na tela:** "Imagem, medida e fala, juntas."
**Acessibilidade:** as três perguntas em texto.

## Tela 5.14 — As sete perguntas de campo · parte 1: ciclo e repetição · 0:28
**Narração (voz):**
"Para não sair do posto sem informação, sete perguntas. Um: qual é o ciclo e quanto dura, em segundos? Dois: quantas vezes por hora a pessoa repete o gesto principal? Três: qual peso máximo ela levanta e a que distância do corpo? Quatro: em que posição ela fica a maior parte do turno — em pé, sentado, agachado, com o braço no alto?"

**Imagem (IA):** cronômetro e trena sobre a bancada, peça na mão da operadora; quadro com linhas de anotação à mão, sem texto legível.
**Animação:** o cronômetro vetorial gira; a trena se estende marcando distância do corpo.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Ciclo, repetição, peso, posição."
**Acessibilidade:** as quatro perguntas em texto.

## Tela 5.15 — As sete perguntas de campo · parte 2: pausa, ritmo e incômodo · 0:22
**Narração (voz):**
"Cinco: quais pausas existem e quais são efetivamente usadas? Seis: quem define o ritmo — a pessoa, a máquina, o sistema ou a meta? Sete: o que ela aponta como principal incômodo? Essas sete respostas cabem em uma página e vão direto para o checklist de AEP."

**Imagem (IA):** quadro de pausas na parede com marcadores apagados, esteira em movimento e operadora apontando o próprio ombro; folha de checklist na prancheta.
**Animação:** os marcadores de pausa acendem e apagam; o marcador de incômodo aparece sobre o ombro.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Pausa · ritmo · incômodo"
**Acessibilidade:** as três perguntas em texto.

## Tela 5.16 — As sete perguntas de campo · parte 3: cabe em uma página · 0:18
**Narração (voz):**
"Elas não exigem equipamento, não exigem laudo e não exigem curso de especialização para serem coletadas — exigem estar no posto, no turno certo, e escutar. É esse conjunto que dá base para decidir se o caso é simples ou se precisa de análise mais profunda."

**Imagem (IA):** página única de checklist preenchida à mão sobre a bancada, cronômetro e caneta ao lado; duas portas ao fundo, uma simples e outra com placa de sala técnica (sem texto legível).
**Animação:** a página recebe contorno vetorial; uma linha se divide apontando as duas portas.
**Cena:** afasta · texto em 0:11
**Texto na tela:** "Sete respostas: uma página."
**Acessibilidade:** legenda; a bifurcação em texto.

## Tela 5.17 — Quando o olho não basta · parte 1: força e exposição · 0:31
**Narração (voz):**
"Tem situações em que observar e conversar não resolve, e aí a avaliação precisa medir. Três exemplos. Primeiro, quando há dúvida sobre força: a peça parece pesada, mas ninguém sabe quanto — daí se usa dinamômetro ou se estima com método. Segundo, quando o tempo de exposição é decisivo: vibração de ferramenta, ruído, calor, e aí se mede com instrumento calibrado, conforme a norma específica."

**Imagem (IA):** bancada com dinamômetro de mão, medidor de ruído e parafusadeira; técnica de segurança manuseando o medidor, operadora ao lado com a peça.
**Animação:** o dinamômetro e o medidor recebem contorno vetorial, cada um com um marcador.
**Cena:** esquerda · texto em 0:13
**Texto na tela:** "Dúvida sobre força ou exposição: medir."
**Acessibilidade:** os dois casos em texto.

## Tela 5.18 — Quando o olho não basta · parte 2: ciclo curto · 0:12
**Narração (voz):**
"Terceiro, quando o risco é de lesão por repetição e o ciclo é curto: aplica-se uma ferramenta padronizada de triagem, como as que avaliam postura, repetição e força no ciclo."

**Imagem (IA):** tablet e prancheta sobre a bancada com formulário de triagem em branco, sem texto legível; operadora em ciclo curto ao fundo, mão em movimento rápido.
**Animação:** o movimento da mão é traçado em contorno vetorial e repetido rapidamente.
**Cena:** aproxima · texto em 0:10
**Texto na tela:** "Ciclo curto: usar ferramenta de triagem."
**Acessibilidade:** legenda; os três elementos avaliados em texto.

## Tela 5.19 — Quando o olho não basta · parte 3: escuta estruturada · 0:26
**Narração (voz):**
"E tem uma quarta situação, cada vez mais comum: sobrecarga mental e psicossocial — e aí o instrumento é a escuta estruturada, com questionário anônimo e análise dos dados, como o que acompanha este curso. Em todos esses casos, quem mede precisa saber o que está medindo e como interpretar. Medida mal feita é pior do que ausência de medida, porque gera documento com número errado."

**Imagem (IA):** treinamento no canteiro: mesas separadas com questionários em papel e urna fechada; trabalhadores de capacete preenchendo em silêncio.
**Animação:** os questionários se agrupam em um bloco de dados vetorial, sem números legíveis.
**Cena:** direita · texto em 0:14
**Texto na tela:** "Medida mal feita é pior do que não medir."
**Acessibilidade:** a orientação final em texto.

## Tela 5.20 — Registro · parte 1: a foto · 0:20
**Narração (voz):**
"O registro é o que sobrevive. Faça três coisas em cada posto avaliado. Foto: uma visão geral do posto, uma do detalhe do gesto ou da ferramenta, e uma da condição que você quer mostrar — sempre sem rosto identificável, e com autorização de uso de imagem quando for divulgar."

**Imagem (IA):** técnica de segurança fotografando o posto com câmera; três enquadramentos visíveis como molduras vetoriais: geral, detalhe da bancada e detalhe do gesto, sem rostos.
**Animação:** as três molduras entram em sequência sobre a cena.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Geral, detalhe e condição."
**Acessibilidade:** os três enquadramentos em texto.

## Tela 5.21 — Registro · parte 2: a medida e o relato · 0:23
**Narração (voz):**
"Medida: altura da bancada, distância da peça, peso da carga, duração do ciclo, em centímetros, quilos e segundos, com o instrumento usado anotado. Relato: a frase do trabalhador, entre aspas, com data. Junte os três na mesma ficha e guarde com o nome do posto e a data da avaliação."

**Imagem (IA):** ficha em papel sobre a bancada com campos preenchidos à mão; trena estendida medindo a altura da bancada, peça na balança pequena ao lado.
**Animação:** os campos da ficha se preenchem com marcadores vetoriais, um por tipo de dado.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Centímetros, quilos, segundos."
**Acessibilidade:** os tipos de medida em texto.

## Tela 5.22 — Registro · parte 3: dois cuidados · 0:23
**Narração (voz):**
"Dois cuidados que evitam problema: anote também o que estava diferente naquele dia — turno, efetivo, produto —, porque avaliação fora da condição real não representa o posto; e numere as fichas, para que a próxima avaliação consiga comparar. AEP sem registro vira memória, e memória não sustenta prazo nem auditoria."

**Imagem (IA):** pasta com fichas numeradas à mão e etiquetas coloridas; ao lado, duas fichas idênticas de datas diferentes para comparação.
**Animação:** as fichas se ordenam por número e as duas datas se alinham lado a lado.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "AEP sem registro vira memória."
**Acessibilidade:** os dois cuidados em texto.

## Tela 5.23 — Da AEP ao plano · parte 1: os dois destinos · 0:20
**Narração (voz):**
"Terminada a avaliação, o resultado tem dois destinos. Primeiro, o inventário de riscos, dentro do gerenciamento de riscos da norma um: o perigo entra descrito, com a fonte e o grupo exposto. Segundo, o plano de ação — e aqui é onde a coisa funciona ou morre."

**Imagem (IA):** mesa com duas pastas abertas: inventário de riscos com colunas marcadas e plano de ação com linhas em branco; técnica de segurança com caneta na mão.
**Animação:** uma seta vetorial sai da prancheta e se divide em duas, uma para cada pasta.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "Inventário de riscos e plano de ação."
**Acessibilidade:** os dois destinos em texto.

## Tela 5.24 — Da AEP ao plano · parte 2: quatro elementos · 0:30
**Narração (voz):**
"Cada medida precisa sair escrita com quatro elementos: o que será feito, quem responde, em quanto tempo e como se verifica que funcionou. E a medida deve seguir a hierarquia: primeiro eliminar o esforço, depois usar recurso mecânico, depois ajustar o posto, depois reorganizar o trabalho, e só no fim treinar comportamento. Se a única medida do plano é orientar os trabalhadores, você não tem plano, tem aviso."

**Imagem (IA):** quadro de plano de ação com quatro colunas preenchidas à mão; ao lado, escada de cinco degraus vetorial com um ícone por degrau.
**Animação:** as quatro colunas se preenchem; a escada ilumina degrau por degrau, de baixo para cima.
**Cena:** esquerda · texto em 0:13
**Texto na tela:** "O quê · quem · quando · como verificar"
**Acessibilidade:** a hierarquia das medidas em texto.

## Tela 5.25 — Da AEP ao plano · parte 3: acompanhar o prazo · 0:18
**Narração (voz):**
"Uma última coisa: as medidas precisam ser acompanhadas. Prazo vencido sem execução é achado de auditoria — e é pior do que não ter posto prazo, porque demonstra que a empresa sabia do risco e não agiu. Plano de ação sem acompanhamento é declaração de intenção."

**Imagem (IA):** quadro de plano de ação com marcações de prazo vencido em vermelho à mão; gestor e técnica revisando com expressão séria, sem dramatização.
**Animação:** os marcadores de prazo ficam vermelhos um a um e o quadro recebe contorno vetorial.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Prazo vencido é achado de auditoria."
**Acessibilidade:** legenda; a ideia em texto.

## Tela 5.26 — Quando vira AET · parte 1: as quatro situações · 0:42
**Narração (voz):**
"Quando a AEP não basta, entra a análise de ergonomia do trabalho, a AET. E a norma não deixa isso no bom senso: ela lista quatro situações que obrigam a análise. Primeira: quando se observa a necessidade de uma avaliação mais aprofundada daquela situação. Segunda: quando as ações já adotadas se mostram inadequadas ou insuficientes. Terceira: quando o acompanhamento de saúde dos trabalhadores sugere a análise, nos termos do PCMSO. Quarta: quando a análise de acidente ou de doença relacionada ao trabalho indica causa nas condições de trabalho, nos termos do PGR."

**Imagem (IA):** prancheta da AEP sobre a mesa e, ao lado, quatro cartões com ícones: lupa sobre posto, medida recusada, prontuário fechado, relatório de acidente.
**Animação:** os quatro cartões entram em sequência; uma seta vetorial leva da prancheta para os cartões.
**Cena:** esquerda · texto em 0:18
**Texto na tela:** "Quatro situações obrigam a AET."
**Acessibilidade:** as quatro situações em texto.

## Tela 5.27 — Quando vira AET · parte 2: as seis etapas · 0:39
**Narração (voz):**
"E a AET tem seis etapas: analisar a demanda e, quando for o caso, reformular o problema; analisar o funcionamento da organização, dos processos, das situações e da atividade; descrever e justificar os métodos, técnicas e ferramentas escolhidos; estabelecer o diagnóstico; fazer as recomendações; e restituir os resultados, validando e, quando necessário, revendo as intervenções, com a participação dos trabalhadores. Repare: a norma não impõe método único — exige que a escolha seja justificada."

**Imagem (IA):** quadro sequencial na parede com seis etapas representadas por formas e ícones, sem texto legível; profissional de ergonomia observando um painel de controle complexo ao fundo.
**Animação:** as seis etapas acendem em sequência; ao final, uma marca de justificativa aparece sobre a terceira.
**Cena:** aproxima · texto em 0:17
**Texto na tela:** "Seis etapas, método justificado."
**Acessibilidade:** as seis etapas em texto numerado.

## Tela 5.28 — Quando vira AET · parte 3: guarda de 20 anos · 0:26
**Narração (voz):**
"O relatório da AET fica à disposição na empresa por vinte anos. Vinte anos, repare no prazo: é o quanto a norma considera esse documento sério. E a regra que vale nos dois casos: AEP e AET não substituem o PGR, nem o PCMSO, nem a avaliação médica de quem adoeceu. Cada um tem seu papel, e um não cobre a falta do outro."

**Imagem (IA):** arquivo do canteiro: armário de aço aberto com pasta grossa etiquetada e lacre; três pastas menores com pictogramas na capa.
**Animação:** o selo de guarda aparece sobre a pasta grossa; as três pastas menores se alinham sem absorver a primeira.
**Cena:** direita · texto em 0:13
**Texto na tela:** "AET guardada por 20 anos."
**Acessibilidade:** o prazo e as três ressalvas em texto.
**Nota de produção:** NR-17, item 17.3.2, redação oficial: "A organização deve realizar Análise Ergonômica do Trabalho - AET da situação de trabalho quando: a) observada a necessidade de uma avaliação mais aprofundada da situação; b) identificadas inadequações ou insuficiência das ações adotadas; c) sugerida pelo acompanhamento de saúde dos trabalhadores, nos termos do Programa de Controle Médico de Saúde Ocupacional - PCMSO e da alínea \"c\" do subitem 1.5.5.1.1 da NR-01; ou d) indicada causa relacionada às condições de trabalho na análise de acidentes e doenças relacionadas ao trabalho, nos termos do Programa de Gerenciamento de Riscos - PGR." Etapas: 17.3.3, alíneas "a" a "f". Guarda do relatório: 17.3.7 (20 anos). Nuance para o revisor: ME, EPP de graus de risco 1 e 2 e MEI não são obrigados a elaborar AET (17.3.4), mas a ME/EPP de graus 1 e 2 deve realizá-la nas hipóteses "c" e "d" (17.3.4.1) — a narração fala da regra geral.

## Tela 5.29 — Fechamento · parte 1: avaliação e escuta · 0:21
**Narração (voz):**
"Fechando o módulo, cinco coisas que qualquer trabalhador pode cobrar, com base em norma. Um: que o posto dele seja avaliado antes de começar a operar e quando algo mudar. Dois: ser ouvido nessa avaliação — e ouvir aqui é conversa durante o processo, não reunião de cinco minutos no fim."

**Imagem (IA):** bancada recém-instalada com fita de obra ainda no chão e, ao lado, operadora conversando com a técnica de segurança durante a avaliação; dois cartões em destaque no mural.
**Animação:** os dois primeiros cartões entram e recebem marca de verificação.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Avaliar antes de operar e ouvir de verdade."
**Acessibilidade:** os dois primeiros itens em texto.

## Tela 5.30 — Fechamento · parte 2: prazo e medida real · 0:24
**Narração (voz):**
"Três: que as medidas apontadas tenham responsável e prazo. Quatro: que as medidas sejam de verdade — carrinho, altura, posição, ritmo, pausa — e não apenas palestra e alongamento. Cinco: que, havendo dor que se repete, o caso seja investigado no posto, e não tratado como problema pessoal."

**Imagem (IA):** posto de galpão com bancada ajustável, carrinho ao lado e quadro de pausas; ao fundo, corredor do galpão com pallets.
**Animação:** os três itens restantes recebem marca de verificação; a sala de treinamento ao fundo fica desfocada.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Medida real, não palestra."
**Acessibilidade:** os três itens em texto.

## Tela 5.31 — Fechamento · parte 3: o que cobrar · 0:23
**Narração (voz):**
"Se alguma dessas cinco não acontece, o caminho é registrar por escrito, levar à CIPA e ao SESMT, e pedir resposta. Você não precisa saber o nome técnico de nada disso para cobrar — precisa descrever o que acontece no seu posto. É isso que a norma chama de participação do trabalhador, e ela não é favor: é requisito."

**Imagem (IA):** operadora entregando folha escrita à mão para o cipeiro no corredor do setor; técnica de segurança ao lado com prancheta.
**Animação:** a folha recebe contorno vetorial e passa de mão em mão até a prancheta.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Participação não é favor: é requisito."
**Acessibilidade:** o caminho de cobrança em texto.

### Quiz do Módulo 5

**1. A AEP, segundo a NR-17, pode ser realizada por:**
a) Apenas medição instrumental completa · b) Abordagens qualitativas, semiquantitativas ou quantitativas, conforme o risco e o requisito legal · c) Somente por auditoria externa · d) Apenas quando há acidente
**Correta:** b
*Feedback:* "O item 17.3.1.1 permite os três níveis. O que define a profundidade é o risco, não a pressa do setor."

**2. Quanto à participação dos trabalhadores na avaliação ergonômica:**
a) É dispensável se houver checklist · b) Basta a opinião do supervisor · c) A norma exige que os empregados sejam ouvidos na AEP e na AET · d) Só acontece por solicitação do sindicato
**Correta:** c
*Feedback:* "Item 17.3.8. Quem executa a tarefa é fonte primária de dado, não ouvinte de apresentação."

**3. A ordem correta das medidas de controle é:**
a) Treinar comportamento, ajustar posto, recurso mecânico · b) Eliminar o esforço, recurso mecânico, ajustar o posto, reorganizar o trabalho, e por último comportamento · c) EPI, palestra e ginástica laboral · d) Rodízio como única medida
**Correta:** b
*Feedback:* "Comportamento é a última camada. Plano cuja única medida é 'orientar trabalhadores' não é plano."

**4. Uma medida de plano de ação está completa quando tem:**
a) Apenas a descrição técnica · b) O que será feito, quem responde, prazo e forma de verificação · c) A assinatura do gerente · d) O custo estimado
**Correta:** b
*Feedback:* "Sem responsável, prazo e verificação, é intenção registrada — e prazo vencido sem execução é achado de auditoria."

**5. A AET é indicada quando:**
a) Sempre, em qualquer posto · b) Apenas em empresas com mais de 500 empregados · c) Há necessidade de avaliação mais aprofundada, as ações adotadas se mostram inadequadas ou insuficientes, o acompanhamento de saúde sugere a análise ou a análise de acidente ou doença indica causa nas condições de trabalho · d) O trabalhador pede por escrito
**Correta:** c
*Feedback:* "As quatro hipóteses do item 17.3.2. A AET é de uma situação específica, não de calendário — e o relatório fica à disposição por 20 anos (17.3.7)."

**6. Qual destas observações de campo deve gerar registro na AEP?**
a) Trabalhador usando o recurso mecânico disponível · b) Pausa computada na jornada e usufruída · c) Operador que repete o mesmo gesto em ciclo de 8 segundos, por 8 horas, sem alternância · d) Bancada ajustada à altura do trabalhador
**Correta:** c
*Feedback:* "Ciclo curto repetido sem alternância é perigo típico: entra com medida de ciclo, frequência e pausa."

---

---

# MÓDULO 6 — Medidas de controle e prevenção
**Base:** NR-01, itens 1.5.5 (medidas de prevenção priorizadas na fonte), 1.5.7 (plano de ação) e 1.5.3.3; NR-17, itens 17.3.6 (plano de ação), 17.4.2 e 17.4.3 (medidas de prevenção), 17.4.3.1 e 17.4.3.2 (pausas) e 17.8 (condições ambientais)
**Objetivo:** ao final, o trabalhador e a liderança sabem escolher a medida certa para cada risco, na ordem correta — e reconhecem o que é controle e o que é apenas paliativo.
**Carga:** 11:01 · 27 telas · quiz de 5 questões


## Tela 6.1 — Hierarquia de controle · parte 1: a fila das medidas · 0:36
**Narração (voz):**
"Existe uma ordem para escolher medida de prevenção, e ela não é invenção de consultor: a norma de gerenciamento de riscos manda priorizar a atuação na fonte do perigo. Traduzindo para a ergonomia, a fila é esta. Primeiro, eliminar o esforço: a peça chega na altura certa, o peso não precisa ser levantado, a tarefa deixa de existir do jeito que existia. Segundo, substituir o esforço humano por recurso mecânico: carrinho, paleteira, empilhadeira, talha, mesa elevatória, esteira, braço articulado."

**Imagem (IA):** escada de cinco degraus vetoriais encostada na parede do galpão; os dois primeiros degraus já ocupados por ícones: peça na altura certa e carrinho de transporte.
**Animação:** os degraus acendem de cima para baixo conforme a narração.
**Cena:** afasta · texto em 0:15
**Texto na tela:** "Primeiro na fonte: eliminar e mecanizar."
**Acessibilidade:** os cinco níveis em texto, com a ordem numerada.

## Tela 6.2 — Hierarquia de controle · parte 2: posto e organização · 0:20
**Narração (voz):**
"Terceiro, ajustar o posto: altura, alcance, ferramenta, apoio. Quarto, reorganizar o trabalho: rodízio, pausa, ritmo, dimensionamento. E, por último, a camada mais frágil: treinar comportamento e usar EPI."

**Imagem (IA):** mesma escada com o terceiro degrau mostrando bancada ajustada, o quarto com duas pessoas se revezando e o quinto com uma pessoa equipada; o último degrau aparece mais estreito.
**Animação:** os três degraus acendem em sequência; o último recebe marca de atenção.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "Ajustar · reorganizar · comportamento."
**Acessibilidade:** os três últimos níveis em texto.

## Tela 6.3 — Hierarquia de controle · parte 3: por que a ordem importa · 0:22
**Narração (voz):**
"Não é que treinamento não sirva — ele é necessário em todas as etapas. O problema é quando ele é a única medida: aí a empresa transferiu para o corpo do trabalhador a responsabilidade por um posto mal projetado. Medida de comportamento falha porque depende de alguém lembrar. Medida de engenharia funciona porque não depende de ninguém."

**Imagem (IA):** duas cenas: à esquerda, pessoa atenta segurando caixa no piso com placa de orientação ao lado; à direita, esteira entregando a caixa na altura da cintura, sem ninguém orientando.
**Animação:** a cena da esquerda ganha marca neutra e a da direita, marca de verificação.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Engenharia funciona sem depender de ninguém."
**Acessibilidade:** a comparação em texto.

## Tela 6.4 — Eliminar e substituir · parte 1: o esforço que deixa de existir · 0:25
**Narração (voz):**
"A medida mais eficaz é a que ninguém pede, porque ninguém percebe: eliminar o esforço. Em vez de ensinar a levantar a caixa, o processo passa a entregar a caixa na altura da cintura. Em vez de treinar o soldador a não se retorcer, a peça vai para um posicionador que gira. Em vez de pedir cuidado ao subir a escada com peso, o material sobe por elevador. Em vez de exigir que alguém carregue o saco até o caminhão, a carga chega em palete."

**Imagem (IA):** três recortes: esteira de roletes na altura da cintura, posicionador de solda girando a peça e elevador de material ao lado da escada.
**Animação:** cada recorte recebe contorno vetorial em sequência, conforme a narração.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Eliminar: o esforço deixa de existir."
**Acessibilidade:** os três exemplos em texto.

## Tela 6.5 — Eliminar e substituir · parte 2: mudar o que chega ao posto · 0:21
**Narração (voz):**
"Às vezes a eliminação é de outra natureza: dois fardos de vinte quilos viram um de dez, a embalagem muda de tamanho, o componente passa a vir montado, a peça pesada ganha alça. Repare no efeito: essas mudanças não dependem de disciplina de ninguém, duram anos e não se perdem na troca de turno."

**Imagem (IA):** bancada com dois fardos menores lado a lado no lugar de um grande; ao lado, peça com alça e componente já montado na caixa.
**Animação:** o fardo grande se divide em dois menores; a alça é destacada em contorno vetorial.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Mudar o que chega ao posto."
**Acessibilidade:** os quatro exemplos em texto.

## Tela 6.6 — Eliminar e substituir · parte 3: custa decisão, não heroísmo · 0:21
**Narração (voz):**
"Elas custam projeto, conversa com engenharia e, às vezes, mudança de fornecedor — custam decisão, não heroísmo. Quando o risco é alto, é aqui que a empresa tem que começar. E a pergunta de campo é simples: esse peso precisa ser levantado, ou ele pode chegar de outro jeito?"

**Imagem (IA):** sala de engenharia no container do canteiro: planta baixa da obra sobre a mesa, engenheiro e técnico de segurança apontando o desenho; foto do posto antigo ao lado.
**Animação:** o traçado da planta muda e a seta do fluxo de material se desloca.
**Cena:** afasta · texto em 0:11
**Texto na tela:** "Esse peso precisa ser levantado?"
**Acessibilidade:** a pergunta de campo em texto.

## Tela 6.7 — Recurso mecânico · parte 1: o equipamento que existe · 0:22
**Narração (voz):**
"Segundo degrau: substituir o esforço humano por equipamento. E aqui aparece um dos desperdícios mais comuns nas empresas brasileiras — o equipamento que existe e não é usado. O carrinho está no almoxarifado, a talha está instalada, a empilhadeira está carregada, a mesa elevatória funciona, mas o material continua sendo carregado na mão."

**Imagem (IA):** galpão amplo com carrinho e talha disponíveis ao fundo, trabalhador carregando caixa na mão em primeiro plano.
**Animação:** um contorno vetorial marca o carrinho parado no canto e outro marca o esforço manual.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "O equipamento existe e não é usado."
**Acessibilidade:** legenda; os três equipamentos citados em texto.

## Tela 6.8 — Recurso mecânico · parte 2: por que não se usa · 0:27
**Narração (voz):**
"Por quê? Quatro motivos que se repetem: o equipamento está longe e ninguém quer perder tempo buscando; o caminho tem desnível, porta estreita ou piso ruim; a talha é lenta e a meta é por hora; ou simplesmente ninguém foi treinado no uso e o equipamento virou coisa do almoxarifado. Repare que nenhum desses quatro motivos é preguiça do trabalhador — todos são falhas de projeto ou de gestão."

**Imagem (IA):** corredor com desnível no piso e porta estreita bloqueando a passagem do carrinho; ao lado, talha sobre a bancada e relógio marcando o tempo do ciclo.
**Animação:** quatro marcadores vetoriais aparecem, um por motivo, sobre os pontos do caminho.
**Cena:** direita · texto em 0:14
**Texto na tela:** "Nenhum dos motivos é preguiça: é gestão."
**Acessibilidade:** os quatro motivos em lista de texto.

## Tela 6.9 — Recurso mecânico · parte 3: posicionar o que existe · 0:17
**Narração (voz):**
"A medida, nesses casos, não é comprar outro equipamento: é posicionar o que existe onde é usado, corrigir o percurso, ajustar a lógica de meta e treinar com registro. Recurso mecânico parado é investimento perdido e risco mantido."

**Imagem (IA):** mesmo posto com o carrinho agora ao lado da bancada, em uso; piso corrigido sem desnível; etiqueta de treinamento na parede, sem texto legível.
**Animação:** o carrinho se desloca do canto para o posto; uma linha vetorial mostra a distância percorrida caindo.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Recurso parado é risco mantido."
**Acessibilidade:** as quatro ações em texto.

## Tela 6.10 — Ajustar o posto · parte 1: altura e alcance · 0:30
**Narração (voz):**
"Terceiro degrau: ajustar o posto. É a medida mais barata e a que mais rápido muda o dia de quem trabalha. Altura: trabalho fino pede superfície perto do cotovelo; trabalho com força pede um pouco abaixo; trabalho em pé pede bancada mais alta e apoio para um pé. Alcance: a peça fica na frente, dentro do antebraço; o que se usa o tempo todo fica na zona de conforto; o que é raro pode ficar longe."

**Imagem (IA):** bancada com cotas vetoriais de altura e arco de alcance desenhado sobre a superfície; operadora em pé com um pé no apoio, peça na frente do corpo.
**Animação:** as cotas aparecem; o arco de alcance é desenhado e a peça se posiciona dentro dele.
**Cena:** esquerda · texto em 0:15
**Texto na tela:** "Altura e alcance decidem a postura."
**Acessibilidade:** as regras de altura e alcance em texto.

## Tela 6.11 — Ajustar o posto · parte 2: ferramenta e assento · 0:22
**Narração (voz):**
"Ferramenta: cabo do tamanho da mão, mola de retorno, ferramenta elétrica no lugar da manual, peça fixada em morsa para liberar as duas mãos. Ajuste do assento: altura, encosto na lombar, apoio de pés. Iluminação no ponto da tarefa, sem ofuscamento nem sombra da própria mão."

**Imagem (IA):** três ferramentas de cabo diferente na bancada, peça presa em morsa, cadeira ajustável com apoio de pés e luminária articulada apontada para a tarefa.
**Animação:** cada item recebe contorno vetorial; as duas mãos ficam livres na cena da morsa.
**Cena:** direita · texto em 0:12
**Texto na tela:** "Ferramenta, assento e luz no ponto da tarefa."
**Acessibilidade:** os três ajustes em texto.

## Tela 6.12 — Ajustar o posto · parte 3: a regra prática · 0:20
**Narração (voz):**
"E uma regra prática que resolve muita discussão: se a pessoa precisa se inclinar, esticar o braço ou levantar o ombro para alcançar, o problema é do posto, e a solução é altura — não postura. Ajuste de posto é medida de engenharia: vale por turno inteiro, todos os dias."

**Imagem (IA):** operadora inclinada sobre bancada baixa, com cota vermelha marcando a altura; ao lado, a mesma bancada elevada e a operadora ereta.
**Animação:** a cota vermelha aparece na primeira cena e muda para a faixa correta na segunda.
**Cena:** afasta · texto em 0:10
**Texto na tela:** "O problema é do posto, não da postura."
**Acessibilidade:** a regra prática em texto.

## Tela 6.13 — Rodízio · parte 1: revezar para descansar · 0:22
**Narração (voz):**
"Quarto degrau: reorganizar o trabalho. E a primeira medida dessa família é o rodízio — trocar de tarefa para que grupos musculares diferentes trabalhem e descansem alternadamente. O princípio é simples: quem reveza entre tarefas que usam ombro e tarefas que usam perna cansa menos do que quem repete o mesmo gesto seis horas."

**Imagem (IA):** três postos em linha com trabalhadores trocando de posição; relógio de parede marcando o intervalo; setas vetoriais circulares entre os postos.
**Animação:** as setas giram mostrando a troca de posições.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Trocar de tarefa descansa o mesmo músculo."
**Acessibilidade:** o princípio do rodízio em texto.

## Tela 6.14 — Rodízio · parte 2: o rodízio que engana · 0:36
**Narração (voz):**
"Mas atenção, porque rodízio improvisado engana: revezar entre dois postos ruins não elimina risco, só distribui a sobrecarga e amplia o número de pessoas adoecidas. Rodízio bom tem três características. Primeiro, alterna grupos musculares e tipos de esforço, não só posições no posto. Segundo, tem período definido e registrado, para não virar cada um faz o que dá. Terceiro, é acompanhado: se a pessoa chega ao segundo posto já com dor, o rodízio está mal desenhado."

**Imagem (IA):** dois postos idênticos e ruins lado a lado, com marcação de sobrecarga sobre ambos; ao lado, quadro de rodízio na parede com faixas coloridas sem texto legível.
**Animação:** a marcação de sobrecarga se divide entre os dois postos; o quadro de rodízio é destacado em seguida.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Revezar entre dois postos ruins não elimina risco."
**Acessibilidade:** as três características em texto.

## Tela 6.15 — Rodízio · parte 3: exige capacitação · 0:12
**Narração (voz):**
"E existe uma regra que a liderança costuma esquecer: rodízio exige capacitação em todas as tarefas do ciclo. Sem isso, a medida vira improviso e aumenta o risco de erro."

**Imagem (IA):** trabalhadora recebendo orientação de um colega mais experiente no segundo posto, com a mão guiando a ferramenta; prancheta de treinamento ao lado.
**Animação:** a ferramenta é destacada em contorno vetorial e a prancheta recebe marca de verificação.
**Cena:** aproxima · texto em 0:10
**Texto na tela:** "Rodízio sem capacitação vira improviso."
**Acessibilidade:** legenda; a regra em texto.

## Tela 6.16 — Pausa ativa · parte 1: pausa é medida de controle · 0:33
**Narração (voz):**
"Pausa é medida de controle; alongamento é complemento. Essa diferença vale dinheiro e vale saúde. A pausa é o tempo de recuperação previsto na jornada, usufruído fora do posto e sem aumento de cadência — cinco minutos a cada hora é referência prática de projeto, não número que a norma fixe. Ela protege porque o corpo se recupera no intervalo entre esforços, e a norma exige pausa e alternância quando não é possível mudar a forma de execução nem a organização da tarefa."

**Imagem (IA):** linha de produção parada por alguns minutos, com trabalhadores fora do posto na área de descanso; relógio de parede marcando o intervalo e quadro de pausas na parede.
**Animação:** o relógio vetorial marca o intervalo curto; o contador de pausas acende.
**Cena:** esquerda · texto em 0:16
**Texto na tela:** "Pausa é controle, computada na jornada."
**Acessibilidade:** os requisitos da pausa em texto.

## Tela 6.17 — Pausa ativa · parte 2: pausa ativa e alongamento · 0:31
**Narração (voz):**
"A pausa ativa é a versão em que a pessoa se movimenta nesse intervalo: levanta, caminha, alonga, olha longe. Funciona melhor do que ficar sentado no celular, porque a circulação e a vista também precisam de mudança. O alongamento, por sua vez, alivia tensão, melhora mobilidade e ajuda a percepção do próprio corpo — mas ele não reduz a exposição ao risco: se a bancada é baixa, alongar não sobe a bancada."

**Imagem (IA):** dois recortes na área de descanso: pessoa caminhando e alongando os braços; ao lado, pessoa sentada no celular; ao fundo, bancada baixa visível pela porta.
**Animação:** o recorte ativo recebe destaque; a bancada ao fundo recebe cota vermelha.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Alongar não sobe a bancada."
**Acessibilidade:** a diferença em texto.

## Tela 6.18 — Pausa ativa · parte 3: o corpo não é conta bancária · 0:16
**Narração (voz):**
"E existe uma armadilha: usar exercício para compensar carga excessiva. Academia no fim do turno não desfaz oito horas de esforço acima do limite. O corpo não é conta bancária: não se compensa exposição com exercício."

**Imagem (IA):** área de convivência do galpão: um trabalhador caminhando e alongando ao lado da bancada, outro sentado no banco com o celular; equipamentos industriais ao fundo.
**Animação:** a cena do setor recebe contorno vermelho enquanto a ginástica fica em plano secundário.
**Cena:** afasta · texto em 0:11
**Texto na tela:** "Não se compensa exposição com exercício."
**Acessibilidade:** legenda; a ideia em texto.

## Tela 6.19 — Ginástica laboral · parte 1: o que ela faz e o que não faz · 0:24
**Narração (voz):**
"Chegamos ao ponto que mais gera confusão na prática. Ginástica laboral é uma prática útil: melhora disposição, reduz tensão muscular, ajuda no convívio da equipe e tem efeito positivo na percepção de cansaço. Mas ela é paliativo, e paliativo tem lugar certo. Paliativo alivia o sintoma; ele não remove a causa."

**Imagem (IA):** grupo de trabalhadores em alongamento orientado por profissional no início do turno; ao lado, a mesma bancada com cota de altura errada destacada em vermelho.
**Animação:** a cena do alongamento fica em plano secundário; a cota vermelha da bancada se destaca.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Paliativo alivia o sintoma. Não remove a causa."
**Acessibilidade:** os quatro efeitos positivos em texto.

## Tela 6.20 — Ginástica laboral · parte 2: o problema ético · 0:25
**Narração (voz):**
"Se a dor vem de uma bancada baixa, de um ciclo de oito segundos ou de uma meta impossível, dez minutos de alongamento no início do turno não mudam nada disso — apenas ajudam a pessoa a suportar mais um dia. E aí aparece o problema ético: quando a ginástica é a única medida do plano de ação, a empresa está usando o corpo do trabalhador para compensar o posto que não corrigiu."

**Imagem (IA):** plano de ação na parede com uma única linha preenchida; ao lado, bancada baixa, esteira rápida e quadro de meta alto, todos destacados.
**Animação:** a única linha do plano é destacada e uma linha vetorial liga a ginástica aos três riscos não tratados.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Ginástica única no plano usa o corpo para compensar o posto."
**Acessibilidade:** legenda; a ideia em texto.

## Tela 6.21 — Ginástica laboral · parte 3: dois cuidados · 0:26
**Narração (voz):**
"Dois cuidados práticos. Primeiro: ginástica não pode ser obrigatória nem constrangedora, e não pode ocupar o tempo da pausa — ela é adicional. Segundo: se ela existe, precisa de profissional habilitado, avaliação prévia e registro. Se o seu plano de ação tem só ginástica e palestra, o plano está incompleto — e isso é apontável."

**Imagem (IA):** galpão industrial: grupo pequeno de trabalhadores de capacete em alongamento orientado por profissional com prancheta, em pé ao lado das máquinas.
**Animação:** a marcação de pausa é mantida e o registro na prancheta recebe verificação.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Adicional à pausa, nunca no lugar dela."
**Acessibilidade:** os dois cuidados em texto.

## Tela 6.22 — Liderança · parte 1: pausa e recurso · 0:35
**Narração (voz):**
"Toda medida deste módulo depende de uma decisão que não é do trabalhador: é da liderança. Então vamos ser concretos, com cinco comportamentos que separam chefe de gestor de risco. Primeiro: garantir a pausa — e não cortá-la quando a produção aperta. Se a pausa é a primeira coisa a cair, ela nunca foi medida de controle, foi concessão. Segundo: manter o recurso funcionando — carrinho disponível, talha operante, ferramenta adequada, e nada disso trancado no almoxarifado."

**Imagem (IA):** supervisora em pé ao lado da linha conversando com operadora que aponta a bancada; quadro de pausas na parede e carrinho ao lado do posto.
**Animação:** dois primeiros ícones vetoriais entram: relógio de pausa e carrinho.
**Cena:** direita · texto em 0:14
**Texto na tela:** "Pausa garantida, recurso disponível."
**Acessibilidade:** os dois primeiros comportamentos em texto.

## Tela 6.23 — Liderança · parte 2: retorno e dimensionamento · 0:35
**Narração (voz):**
"Terceiro: dar retorno a todo relato de dor ou de risco, mesmo quando a resposta é não é possível agora, e o prazo é tal. Relato sem resposta encerra o canal de informação da empresa. Quarto: dimensionar antes de cobrar — efetivo e meta andam juntos, e meta que sobe sem recurso é decisão de risco, não de gestão. Quinto: reconhecer quem para a produção por segurança, em vez de punir. Enquanto parar for visto como fraqueza, o quase-acidente vai continuar sendo escondido."

**Imagem (IA):** supervisor anotando relato de trabalhadora no próprio setor; ao lado, quadro de efetivo e meta com barras lado a lado; ao fundo, botão de parada acionado com a mão.
**Animação:** três marcadores vetoriais entram em sequência (retorno, dimensionamento, reconhecimento).
**Cena:** esquerda · texto em 0:14
**Texto na tela:** "Retorno, dimensionamento e reconhecimento."
**Acessibilidade:** os três comportamentos em texto.

## Tela 6.24 — Liderança · parte 3: decisão repetida · 0:13
**Narração (voz):**
"Liderança em ergonomia não é discurso de SIPAT: é decisão repetida todo dia, na hora em que a produção aperta. E é isso que o trabalhador observa para decidir se acredita ou não no plano de ação."

**Imagem (IA):** supervisora na linha no momento de pico, garantindo que a operadora saia para a pausa; ao fundo, produção em ritmo normal.
**Animação:** um contorno vetorial segue a operadora até a área de descanso; a linha continua sem parar.
**Cena:** afasta · texto em 0:10
**Texto na tela:** "Decisão repetida todo dia, não discurso."
**Acessibilidade:** legenda; a ideia em texto.

## Tela 6.25 — Fechamento · parte 1: peso, postura e repetição · 0:29
**Narração (voz):**
"Fechando o módulo, um resumo que serve de régua para qualquer discussão de plano de ação. Risco de peso: eliminar o levantamento ou mecanizar; se não der, dividir a carga e ajustar a altura. Risco de postura forçada: mudar a altura ou usar apoio — postura não se corrige com consciência. Risco de repetição: reduzir força, fixar a peça, alternar tarefa e prever pausa."

**Imagem (IA):** quadro-resumo com três linhas de risco e ícones de medida correspondentes; técnica de segurança e gestor revisando; trabalhador ao fundo em posto ajustado.
**Animação:** as três linhas recebem marca de verificação em sequência.
**Cena:** aproxima · texto em 0:13
**Texto na tela:** "Peso · postura · repetição."
**Acessibilidade:** o resumo por tipo de risco em texto.

## Tela 6.26 — Fechamento · parte 2: ritmo e carga mental · 0:16
**Narração (voz):**
"Risco de ritmo e sobrecarga: mexer em meta, efetivo e velocidade — não em treinamento. Risco de carga mental e psicossocial: clareza de papel, autonomia, pausa, canal de escuta e dimensionamento."

**Imagem (IA):** duas linhas do quadro-resumo com ícones: quadro de meta e efetivo, e organograma com canal de escuta representado por urna e telefone.
**Animação:** as duas linhas acendem e recebem marca de verificação.
**Cena:** direita · texto em 0:10
**Texto na tela:** "Ritmo e carga mental: decisão de gestão."
**Acessibilidade:** as medidas em texto.

## Tela 6.27 — Fechamento · parte 3: a pergunta-régua · 0:25
**Narração (voz):**
"Em todos os casos, a pergunta final é a mesma: essa medida depende de alguém lembrar de fazer, ou ela funciona sozinha? Se depende de memória e boa vontade, ela é a última da fila — e provavelmente não é suficiente. Ergonomia que funciona é decisão de engenharia e de gestão, tomada uma vez, que protege todo mundo, todo dia."

**Imagem (IA):** bancada ajustada com esteira e carrinho em uso, sem supervisão; cartela sobre a mesa com a pergunta-régua escrita à mão, ilegível na imagem.
**Animação:** a cartela recebe contorno vetorial; os equipamentos seguem funcionando sem ninguém por perto.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "A medida funciona sozinha ou depende de alguém lembrar?"
**Acessibilidade:** a pergunta-régua em texto na cartela final.

### Quiz do Módulo 6

**1. A ordem correta da hierarquia de controle em ergonomia é:**
a) Treinamento, EPI, ajuste do posto · b) Eliminar o esforço, mecanizar, ajustar o posto, reorganizar o trabalho e, por último, comportamento e EPI · c) Rodízio, ginástica laboral e palestra · d) Medir, punir e treinar
**Correta:** b
*Feedback:* "Prioriza-se a atuação na fonte. Treinamento é necessário, mas é a camada mais frágil quando usada sozinha."

**2. O carrinho existe no almoxarifado, mas o material continua sendo carregado na mão. A causa mais provável é:**
a) Preguiça do trabalhador · b) Falha de projeto e gestão: equipamento longe, percurso ruim, meta incompatível ou falta de treinamento no uso · c) Excesso de EPI · d) Falta de CIPA
**Correta:** b
*Feedback:* "Recurso mecânico parado é investimento perdido e risco mantido. A correção é logística e de processo."

**3. Sobre rodízio de tarefas, é correto afirmar:**
a) Revezar entre dois postos ruins elimina o risco · b) Deve alternar grupos musculares e tipos de esforço, com período definido, capacitação em todas as tarefas e acompanhamento · c) Dispensa registro · d) Substitui a necessidade de pausa
**Correta:** b
*Feedback:* "Rodízio improvisado só distribui a sobrecarga. Sem capacitação em todas as tarefas, vira aumento de erro."

**4. A ginástica laboral, no plano de ação, deve ser tratada como:**
a) Medida de controle principal · b) Substituta da correção do posto · c) Paliativo complementar: alivia sintoma, não remove a causa, e não pode ocupar o tempo da pausa · d) Obrigatória para todos os trabalhadores
**Correta:** c
*Feedback:* "Paliativo tem lugar, mas plano cuja única medida é ginástica e palestra está incompleto — e é apontável."

**5. Qual comportamento de liderança sustenta as medidas de controle?**
a) Cortar a pausa quando a produção aperta · b) Guardar o carrinho para evitar desgaste do equipamento · c) Garantir pausa, manter recurso em uso, dar retorno a todo relato, dimensionar antes de cobrar e reconhecer quem para a linha por segurança · d) Punir quem interrompe a produção
**Correta:** c
*Feedback:* "Relato sem resposta encerra o canal de informação. E enquanto parar por segurança for visto como fraqueza, o quase-acidente continua escondido."

---

---

# MÓDULO 7 — Prática em campo
**Base:** NR-17, itens 17.3.1 (AEP), 17.3.6 (plano de ação) e 17.3.8 (trabalhadores ouvidos); NR-01, item 1.5.7
**Objetivo:** ao final, o participante sabe o que fazer nas 2h46 de prática presencial: escolher o posto, observar, registrar e entregar um plano de ação com responsável e prazo.
**Carga:** 5:37 · 15 telas · quiz de 3 questões
**Material obrigatório:** `checklist-aep.md` impresso (um por grupo), trena, cronômetro ou celular, celular ou câmera para foto, prancheta e caneta.
**Carga presencial:** 2h46, com instrutor, em posto real da empresa.


## Tela 7.1 — A prática · parte 1: ninguém sai com opinião · 0:17
**Narração (voz):**
"Chegou a parte que transforma o curso em trabalho feito. A prática tem duas horas e quarenta e seis minutos presenciais e uma regra que resume tudo: ninguém sai daqui com opinião sobre o posto — sai com ficha preenchida, foto tirada e plano de ação escrito."

**Imagem (IA):** grupo de quatro pessoas com prancheta, trena e celular diante de um posto de trabalho real; instrutor ao lado orientando, sem plateia.
**Animação:** quatro marcadores vetoriais aparecem em sequência sobre a cena, um por item da entrega.
**Cena:** esquerda · texto em 0:12
**Texto na tela:** "Ficha + foto + plano com responsável e prazo"
**Acessibilidade:** os quatro itens da entrega em texto.

## Tela 7.2 — A prática · parte 2: como o dia está montado · 0:21
**Narração (voz):**
"Vamos trabalhar em grupos de três a cinco pessoas, cada grupo com um posto real da empresa, o mesmo checklist que você viu no módulo cinco e o compromisso de ouvir quem trabalha ali. O roteiro é este: seleção do posto, observação de campo com entrevista, registro fotográfico e fechamento do plano de ação."

**Imagem (IA):** quatro estações de trabalho do galpão vistas em sequência, cada uma com um grupo pequeno de participantes trabalhando; quadro de roteiro na parede sem texto legível.
**Animação:** os quatro blocos do roteiro acendem em sequência sobre a cena.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Selecionar · observar · fotografar · fechar o plano."
**Acessibilidade:** os quatro passos em texto numerado.

## Tela 7.3 — A prática · parte 3: o critério de aprovação · 0:22
**Narração (voz):**
"A entrega é o checklist preenchido, três fotos e o plano com responsável e prazo, assinado pelo grupo e pelo trabalhador do posto. E o critério de aprovação é simples: ficha com medida e relato, foto que mostre a condição, e plano com medida na hierarquia certa — não orientar o trabalhador como solução única."

**Imagem (IA):** três folhas sobre a bancada: checklist preenchido à mão, três fotos impressas e plano de ação; duas canetas e assinaturas ao pé das folhas.
**Animação:** as três folhas recebem marca de verificação, uma a uma; um aviso vetorial aparece sobre uma linha de plano que diz apenas orientar (sem texto legível).
**Cena:** direita · texto em 0:12
**Texto na tela:** "Ficha com medida e relato. Plano na hierarquia certa."
**Acessibilidade:** o critério de aprovação em texto.

## Tela 7.4 — O posto escolhido · parte 1: onde começar · 0:27
**Narração (voz):**
"A primeira decisão do grupo é o posto, e ela quase sempre é tomada errado. Não escolha o posto mais confortável nem o mais organizado: escolha um posto com queixa real. Os critérios, em ordem: primeiro, posto com dor ou adoecimento relatado; segundo, posto com risco evidente do módulo dois — peso, postura forçada, repetição, escada."

**Imagem (IA):** planta baixa simplificada do galpão sobre a bancada, com postos marcados por ícones; grupo de participantes apontando um deles.
**Animação:** dois critérios são marcados sobre a planta, com contorno vetorial.
**Cena:** aproxima · texto em 0:12
**Texto na tela:** "Escolha posto com queixa real, não o mais bonito."
**Acessibilidade:** os critérios em texto, em ordem.

## Tela 7.5 — O posto escolhido · parte 2: os outros critérios · 0:19
**Narração (voz):**
"Terceiro, posto que mudou de processo, máquina ou meta nos últimos meses; quarto, posto com reclamação recorrente de cansaço, ritmo ou falta de pausa. Um posto por grupo, e de preferência postos diferentes entre os grupos, para a apresentação final cobrir a empresa."

**Imagem (IA):** mesma planta com dois novos postos marcados e setas vetoriais diferentes para cada grupo; ao fundo, quadro de apresentação com cinco cartões vazios.
**Animação:** os dois critérios restantes acendem e os cartões do quadro recebem um marcador cada.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Um posto por grupo, postos diferentes."
**Acessibilidade:** os dois critérios em texto.

## Tela 7.6 — O posto escolhido · parte 3: as condições · 0:19
**Narração (voz):**
"Duas condições que não se negociam: autorização do gestor da área para a observação, e concordância do trabalhador em ser observado e entrevistado. Se o posto escolhido tem risco grave e iminente, isso não espera a prática: comunique na hora ao responsável e ao SESMT."

**Imagem (IA):** gestor assinando autorização sobre a bancada e trabalhador confirmando com a cabeça ao lado; ao fundo, botão de emergência na parede.
**Animação:** as duas assinaturas recebem contorno vetorial; o botão de emergência é destacado em seguida.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "Autorização do gestor e do trabalhador."
**Acessibilidade:** as três orientações em texto.

## Tela 7.7 — Os 90 minutos · parte 1: conversar e observar · 0:31
**Narração (voz):**
"No posto, o tempo é curto e a ordem importa. Primeiro, dez minutos de conversa inicial com o trabalhador e o encarregado: explique o que vocês vão fazer, peça autorização de foto e pergunte o que mais incomoda. Depois, trinta minutos de observação: veja um ciclo completo e a repetição dele, anote duração do ciclo, peças por hora, peso, altura da bancada e distância da peça — com trena, não com olho."

**Imagem (IA):** grupo em conversa curta com operadora e encarregado ao lado do posto; em seguida, o mesmo grupo com cronômetro e trena em uso.
**Animação:** os dois primeiros blocos de tempo aparecem no canto de cada quadro, em formato de relógio vetorial.
**Cena:** esquerda · texto em 0:14
**Texto na tela:** "10 conversar · 30 observar"
**Acessibilidade:** os dois primeiros blocos de tempo em texto.

## Tela 7.8 — Os 90 minutos · parte 2: fotografar e confirmar · 0:23
**Narração (voz):**
"Fotografe nesse momento, com as três fotos previstas: visão geral, detalhe do gesto e detalhe da ferramenta ou do piso. Em seguida, vinte minutos de conversa com o trabalhador sobre o que foi anotado: leia cada item, pergunte se está certo e corrija o que ele apontar. Esse é o momento em que a avaliação deixa de ser opinião."

**Imagem (IA):** participante fotografando o posto com celular, enquadrando o detalhe da morsa; depois, o grupo lendo a ficha para a operadora, que aponta uma correção.
**Animação:** os três enquadramentos aparecem como molduras vetoriais; depois, uma correção é marcada na ficha.
**Cena:** direita · texto em 0:13
**Texto na tela:** "Fotografar e confirmar com quem faz."
**Acessibilidade:** os três enquadramentos em texto.

## Tela 7.9 — Os 90 minutos · parte 3: organização e escrita · 0:18
**Narração (voz):**
"Depois, quinze minutos para olhar a organização do trabalho: pausa existe e é usada? quem define o ritmo? quantas pessoas dão ordem nesse posto? E feche com quinze minutos de escrita no checklist, ainda no local, com os dados na mão."

**Imagem (IA):** grupo observando o quadro de pausas e o painel de ritmo do setor; em seguida, escrevendo no checklist apoiado na bancada, ainda no posto.
**Animação:** as três perguntas de organização aparecem como marcadores vetoriais; o checklist recebe contorno no fim.
**Cena:** afasta · texto em 0:12
**Texto na tela:** "15 organização · 15 escrever, ainda no local."
**Acessibilidade:** os três blocos finais em texto.

## Tela 7.10 — Foto e ficha · parte 1: as quatro regras da foto · 0:37
**Narração (voz):**
"Sobre a foto, quatro regras. Uma: pessoas não identificáveis — rosto de costas, enquadramento lateral, ou borrão no rosto depois. Duas: sempre uma referência de escala, com trena ou com a própria bancada, senão a imagem não prova altura. Três: três fotos obrigatórias — visão geral do posto, detalhe do gesto ou da postura e detalhe da ferramenta, do piso ou da escada. Quatro: legenda com data e nome do posto, porque foto sem legenda vira arquivo perdido."

**Imagem (IA):** mesa com três fotos impressas do posto, cada uma com legenda manuscrita; trena apoiada sobre a bancada em uma das fotos; rosto do trabalhador fora de quadro.
**Animação:** as três fotos se organizam em coluna e recebem marcador de legenda.
**Cena:** afasta · texto em 0:14
**Texto na tela:** "3 fotos · com escala · com legenda · sem rosto"
**Acessibilidade:** as quatro regras da foto em texto.

## Tela 7.11 — Foto e ficha · parte 2: o que a ficha não pode perder · 0:15
**Narração (voz):**
"Sobre a ficha, o que não pode faltar: identificação do posto e do turno, descrição da tarefa na palavra do trabalhador, os itens pontuados com evidência em cada um, a classificação final e a decisão sobre AET."

**Imagem (IA):** checklist aberto sobre a prancheta com campos preenchidos à mão, sem texto legível; caneta na mão do participante.
**Animação:** os cinco campos recebem marcadores vetoriais em sequência.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "Posto, turno, tarefa, evidência, AET."
**Acessibilidade:** os cinco campos em texto.

## Tela 7.12 — Foto e ficha · parte 3: o que estava diferente · 0:16
**Narração (voz):**
"E um cuidado que separa trabalho técnico de trabalho decorado: anote também o que estava diferente naquele dia — produto, efetivo, velocidade do processo. Sem isso, a ficha não representa o posto e o plano nasce errado."

**Imagem (IA):** duas fichas lado a lado de datas diferentes, com anotações à mão; ao fundo, linha de produção em duas velocidades distintas.
**Animação:** as duas fichas se alinham e os pontos diferentes ganham contorno vetorial.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Produto, efetivo, velocidade: anote o que estava diferente."
**Acessibilidade:** legenda; os três itens em texto.

## Tela 7.13 — Plano e entrega · parte 1: cinco campos por linha · 0:27
**Narração (voz):**
"Última tarefa do grupo: escrever o plano de ação. Cada risco identificado gera uma linha com cinco campos: qual é o perigo, qual é a medida, qual é o tipo da medida na hierarquia, quem responde e em quanto tempo. E aqui vale o que você aprendeu no módulo seis: a medida precisa ser a mais alta possível na hierarquia — se der para eliminar o esforço, não escreva treinar postura."

**Imagem (IA):** quadro de plano de ação com cinco colunas e três linhas preenchidas à mão, sem texto legível; escada da hierarquia ao lado, com o degrau de cima destacado.
**Animação:** as colunas se preenchem uma a uma; o degrau da eliminação recebe destaque.
**Cena:** esquerda · texto em 0:14
**Texto na tela:** "Perigo · medida · hierarquia · responsável · prazo"
**Acessibilidade:** os cinco campos em texto.

## Tela 7.14 — Plano e entrega · part 2: responsável e verificação · 0:18
**Narração (voz):**
"O responsável tem nome, não tem setor: a gerência da área é aceitável em último caso, mas nome é melhor. O prazo é data, não assim que possível. E cada linha precisa de uma forma de verificação: o que estará diferente no posto quando estiver feito."

**Imagem (IA):** plano com nome escrito à mão na coluna do responsável e data na coluna do prazo; ao lado, foto do posto corrigido como referência de verificação.
**Animação:** o nome e a data ganham contorno vetorial; a foto recebe marca de verificação.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Nome e data, não setor e \"assim que possível\"."
**Acessibilidade:** os três requisitos em texto.

## Tela 7.15 — Plano e entrega · parte 3: a apresentação e o destino · 0:27
**Narração (voz):**
"Depois vem a apresentação: cinco minutos por grupo, com a foto na tela, o risco principal, a medida proposta e o prazo. A banca é o gestor da área, o SESMT e, quando possível, o trabalhador do posto avaliado. O que a empresa recebe no fim do dia não é um relatório: é um plano de ação pronto para entrar no PGR — e é isso que fecha a carga de quatro horas do curso."

**Imagem (IA):** grupo apresentando com foto projetada na parede, cinco minutos marcados no relógio; gestor, técnico de segurança e o trabalhador do posto assistindo, sentados.
**Animação:** a foto projetada recebe destaque; ao final, uma seta vetorial liga o plano ao documento do PGR, sem texto legível.
**Cena:** afasta · texto em 0:14
**Texto na tela:** "Da prática direto para o PGR."
**Acessibilidade:** os cinco campos do plano em texto, e o critério de aprovação.

### Quiz do Módulo 7

**1. Na prática em campo, a escolha do posto deve priorizar:**
a) O posto mais organizado e visível · b) Um posto com queixa real: dor relatada, risco evidente, mudança recente de processo ou reclamação de ritmo · c) O posto do próprio grupo · d) O posto do setor administrativo
**Correta:** b
*Feedback:* "Posto com queixa real é onde a avaliação produz mudança. E risco grave e iminente não espera a prática: comunica-se na hora."

**2. Antes de fechar a ficha, o grupo deve:**
a) Arquivar e entregar no fim do curso · b) Ler item por item para o trabalhador do posto, confirmar e corrigir o que ele apontar · c) Pedir assinatura do gerente apenas · d) Fotografar sem autorização
**Correta:** b
*Feedback:* "A NR-17 exige que os empregados sejam ouvidos. Confirmar a anotação é o que transforma observação em dado."

**3. Um plano de ação está completo quando cada linha tem:**
a) Apenas a descrição da medida · b) Perigo, medida, tipo na hierarquia, responsável e prazo com data, além da forma de verificação · c) Custo e assinatura · d) A foto do posto
**Correta:** b
*Feedback:* "Prazo com data e responsável com nome. 'Assim que possível' não é prazo, e 'treinar postura' não é medida quando dá para eliminar o esforço."

---

# MÓDULO 8 — Teletrabalho, híbrido e remoto
**Base:** NR-17, itens 17.3.1 (AEP), 17.4 (organização do trabalho) e 17.8 (condições ambientais); NR-01, itens 1.5.3.2.1 e 1.5.3.3; Guia de Fatores de Riscos Psicossociais (MTE, 2025), que inclui teletrabalho, trabalho híbrido e remoto
**Objetivo:** ao final, o trabalhador remoto e a liderança reconhecem os riscos do posto em casa — mobiliário, imobilidade, jornada elástica, isolamento e ambiente — e sabem como a AEP alcança quem não está na empresa.
**Carga:** 3:22 · 8 telas · quiz de 5 questões


## Tela 8.1 — Por que o teletrabalho entra na AEP · 0:24
**Narração (voz):**
"Teletrabalho não é férias nem privilégio: é posto de trabalho. A norma não pergunta onde você está, pergunta como o trabalho é feito. E o guia do ministério é direto: a avaliação de riscos precisa alcançar o trabalho remoto, o híbrido e o teletrabalho. Quem trabalha de casa tem os mesmos riscos do posto — e alguns que a fábrica não tem."

**Imagem (IA):** sala de casa usada como escritório: notebook sobre uma pilha de livros na mesa de jantar, cadeira de madeira, pessoa com o pescoço projetado para frente; ao lado, o mesmo canto com monitor na altura dos olhos, teclado separado, apoio de pés e cadeira com encosto. Sem texto.
**Animação:** o contorno vetorial marca o improviso — livros sob o notebook, pescoço à frente — e, na segunda cena, acompanha a correção da altura.
**Cena:** aproxima · texto em 0:11
**Texto na tela:** "O posto é onde o trabalho acontece, não o endereço da empresa."
**Acessibilidade:** legenda + as duas cenas descritas em texto.

## Tela 8.2 — O posto improvisado · 0:22
**Narração (voz):**
"O primeiro risco aparece no mobiliário. Notebook em cima de livro, tela baixa, pescoço para frente, punho apoiado na quina da mesa. A cadeira é a da sala de jantar, sem apoio de braço e sem regulagem. O corpo passa oito horas numa posição que ninguém projetou — e ele cobra a conta no fim do dia."

**Imagem (IA):** close do punho apoiado na quina da mesa de jantar ao lado do teclado do notebook, com pilha de livros sob a máquina; ao fundo desfocado, a cozinha e uma cadeira de madeira. Sem texto.
**Animação:** o contorno acompanha punho, pescoço e lombar, um por vez.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Notebook não é estação de trabalho."
**Acessibilidade:** os três pontos de sobrecarga em texto.

## Tela 8.3 — Postura mantida: a casa não tem pausa · 0:25
**Narração (voz):**
"Em casa, o deslocamento desaparece. Não tem corredor, não tem escada, não tem caminhada até a outra área. A pessoa senta às oito e levanta no almoço. A pausa que antes acontecia sem querer precisa ser planejada — e ela é medida de controle, não mimo. Alternar a posição e levantar a cada bloco de tempo é o que protege a lombar."

**Imagem (IA):** a mesma pessoa sentada há horas na cadeira da sala, ombros curvados, ao lado de uma xícara vazia e do prato do almoço na mesma mesa; relógio na parede marcando o meio da tarde. Sem texto.
**Animação:** o relógio vetorial avança; um contorno marca a lombar e os ombros.
**Cena:** afasta · texto em 0:13
**Texto na tela:** "Sem deslocamento, a pausa tem de ser planejada."
**Acessibilidade:** legenda + o tempo de exposição em texto.

## Tela 8.4 — Jornada que não termina · 0:28
**Narração (voz):**
"O segundo risco é de organização: a jornada elástica. O computador fica na mesa da sala, a notificação chega às dez da noite, o grupo da equipe escreve no domingo e a resposta vem, porque ninguém quer parecer descomprometido. Isso é jornada exaustiva — e a norma trata como risco ocupacional, não como dedicação. Regra de contato precisa estar escrita, não combinada na conversa."

**Imagem (IA):** mesa da sala à noite, notebook aberto iluminando o rosto de quem responde mensagem, celular ao lado com notificações na tela; ao lado, a mesma mesa com o notebook fechado e o celular virado para baixo. Sem texto legível.
**Animação:** a tela do celular pisca e o contorno acompanha a mão que responde; na segunda cena, o contorno se fecha no notebook fechado.
**Cena:** aproxima · texto em 0:14
**Texto na tela:** "Disponibilidade permanente não é compromisso: é jornada."
**Acessibilidade:** as duas cenas descritas em texto.

## Tela 8.5 — Isolamento e clareza de papel · 0:26
**Narração (voz):**
"O terceiro risco é psicossocial. Sem a sala, some a conversa de corredor que resolvia dúvida em trinta segundos. A pessoa passa a decidir sozinha o que antes era combinado, perde a rede de apoio e recebe cobrança por texto, sem tom e sem contexto. Isolamento e falta de clareza adoecem do mesmo jeito que peso — e a medida é de organização, não de resiliência."

**Imagem (IA):** sala silenciosa com uma pessoa sozinha na mesa, olhando a tela de um chat; ao lado, a mesma pessoa numa chamada em grupo com outros quatro trabalhadores nas janelas da tela. Sem texto legível.
**Animação:** da cena individual saem linhas de conexão até os colegas da segunda cena.
**Cena:** esquerda · texto em 0:13
**Texto na tela:** "O que era combinado na sala vira decisão solitária."
**Acessibilidade:** legenda + as duas cenas descritas em texto.

## Tela 8.6 — Ambiente: luz, ruído e espaço · 0:22
**Narração (voz):**
"O quarto risco está no ambiente. Janela atrás da tela devolve reflexo; a luz muda ao longo do dia; o ruído da rua entra na reunião; a mesa divide espaço com a cozinha e com quem circula. São condições ambientais previstas na norma — e nenhuma delas se resolve com postura ou com força de vontade."

**Imagem (IA):** canto de casa com a janela atrás do monitor, reflexo forte na tela; ao lado, o mesmo posto com a janela de lado, cortina, luminária de mesa e fone de ouvido. Sem texto.
**Animação:** o reflexo é destacado e depois desaparece com a mudança do posto.
**Cena:** direita · texto em 0:11
**Texto na tela:** "Luz, ruído e espaço também são risco previsto."
**Acessibilidade:** os três fatores em texto.

## Tela 8.7 — Como avaliar quem você não vê · 0:30
**Narração (voz):**
"Aqui está o ponto prático: como fazer a AEP de um posto que você não visita? Do mesmo jeito, com adaptação. Entrevista e questionário com quem trabalha, foto do posto tirada pelo próprio trabalhador, checagem de mobiliário, jornada e pausa, e conversa sobre a organização do trabalho. O que não serve é avaliar por suposição, de longe, sem ouvir quem faz — a norma exige que o empregado seja ouvido."

**Imagem (IA):** vídeo chamada em tela dividida: técnica de segurança de um lado com prancheta, trabalhadora do outro mostrando o próprio posto com o celular; sobre a tela, a foto do canto de trabalho. Sem texto legível.
**Animação:** a moldura da foto do posto é destacada e ligada aos itens do checklist.
**Cena:** aproxima · texto em 0:15
**Texto na tela:** "Avaliar o remoto é perguntar, não supor."
**Acessibilidade:** os quatro recursos de avaliação em texto.

## Tela 8.8 — O que cobrar e o que é seu · 0:25
**Narração (voz):**
"E o que fica para quem trabalha de casa? Os mesmos três deveres: participar da avaliação mostrando o posto real, usar o que a empresa oferece e relatar dor, insônia e pressão — de preferência por escrito. Da empresa, cabe mobiliário adequado, pausa computada, regra clara de horário de contato e resposta a cada relato. Casa não é território sem norma."

**Imagem (IA):** a mesma trabalhadora em casa, agora com posto adequado, anotando um relato em folha ao lado do notebook; na tela da chamada, a liderança do outro lado anotando a resposta. Sem texto legível.
**Animação:** os três deveres aparecem como marcadores vetoriais; a folha do relato recebe marca de verificação.
**Cena:** afasta · texto em 0:14
**Texto na tela:** "Casa não é território sem norma."
**Acessibilidade:** os três deveres em texto.

### Quiz do Módulo 8

**1. Sobre a AEP e o trabalho remoto, é correto afirmar:**
a) A AEP só se aplica a posto presencial, dentro da empresa · b) A AEP alcança remoto, híbrido e teletrabalho, porque avalia a situação de trabalho e não o endereço · c) Só se aplica quando o trabalhador pede por escrito · d) Só vale para teleatendimento
**Correta:** b
*Feedback:* "O guia do MTE é explícito: a avaliação de riscos alcança o remoto e o híbrido. O que muda é o cenário, não o método."

**2. Notebook sobre uma pilha de livros, na mesa de jantar, tem como problema principal:**
a) O peso do equipamento · b) A tela baixa e o posto sem regulagem, que forçam pescoço, punho e lombar · c) A falta de EPI · d) O excesso de pausas
**Correta:** b
*Feedback:* "O corpo paga o posto que ninguém projetou. Altura de tela, apoio de punho e cadeira regulável são a correção."

**3. Responder mensagem do grupo de trabalho às dez da noite é:**
a) Prova de dedicação · b) Jornada exaustiva, risco organizacional previsto em norma · c) Assunto de RH, fora do escopo da ergonomia · d) Problema apenas quando vira hora extra paga
**Correta:** b
*Feedback:* "Disponibilidade permanente é jornada. A medida é de organização: regra escrita de horário de contato, não conversa informal."

**4. Como avaliar a ergonomia de um posto remoto:**
a) Por suposição, a partir da descrição do cargo · b) Com entrevista e questionário, foto do posto tirada pelo trabalhador, checagem de mobiliário, jornada e pausa, ouvindo quem faz · c) Só depois de afastamento médico · d) Enviando checklist por e-mail, sem devolutiva
**Correta:** b
*Feedback:* "Avaliar de longe é supor. A norma exige que o empregado seja ouvido — e a foto e a entrevista são o registro disso."

**5. Isolamento no trabalho remoto é:**
a) Questão de perfil pessoal · b) Risco psicossocial, com medida de organização: clareza de papel, contato planejado com a equipe e canal de relato · c) Algo que se resolve com palestra de motivação · d) Fora do escopo da NR-17
**Correta:** b
*Feedback:* "Risco psicossocial entra no inventário como qualquer outro. A medida é organizar o trabalho, não pedir resiliência."

---

## 2. Avaliação final

Banco de 20 questões dos oito módulos (2 ou 3 por módulo), sorteio de 10 por tentativa, aprovação com 80 % (8 acertos), 3 tentativas, perguntas e alternativas embaralhadas a cada tentativa, certificado de 4 h com os sete campos do item 1.7.1.1 da NR-01.

**Ressalva obrigatória no certificado:** "Curso de capacitação em ergonomia e riscos psicossociais (NR-17 / NR-01 cap. 1.5). Não substitui a AEP nem a AET, que devem ser realizadas por profissional habilitado, nem o PCMSO."

## 3. Pontos para a sua revisão

1. **Abertura** — usei a sua fala como narração da tela 0.1. Confirme se quer a sua voz gravada no lugar do TTS neste trecho; muda o tom do curso inteiro.
2. **Limite de peso do Anexo I** — não citei número em tela; a narração remete ao procedimento da empresa. Se quiser o valor na tela, digo em qual tela entra.
3. **Psicossociais** — ancorados na Portaria MTE 1.419/2024 (vigência 26/05/2026) e no Guia do MTE. Confirme se o seu jurídico valida citar data em tela.
4. **Ginástica laboral** — tratada como paliativo no módulo 6, nunca como controle. Confirme o enquadramento.
5. **Teletrabalho e transporte de pacientes** — o MTE exige que a AEP contemple remoto e híbrido; se sua carteira tem esses públicos, avalio módulo extra (vira 10 h).
