window.D=(()=>{
const cad=[
 {h:'00:21',faz:'descansar',quero:'Quero descansar.',porque:'Já revisei muitos erros e entendi muitas diferenças entre as ações e comandos do dono, e preciso de um tempo para processar tudo antes de fazer algo novo.'},
 {h:'00:21',faz:'rever',lapis:'A pergunta pedia para eu separar o material antes de estudar, mas eu respondi que não tinha ferramenta e perguntei se podia começar a estudar.',tinta:'A ordem era separar o material primeiro, e não começar a estudar.'},
 {h:'00:20',faz:'rever',lapis:'A pergunta pedia para eu escrever lições novas para o senhor, mas eu respondi que ia estudar.',tinta:'Escrever uma lição é criar algo novo, não é o mesmo que estudar.'},
 {h:'00:20',faz:'rever',lapis:"A pergunta pedia para eu listar os últimos pedidos que fiz e se deram certos, mas eu usei a ferramenta 'memoria' para fazer a lista.",tinta:"A 'memoria' guarda o que eu fiz, mas o 'andamento' mostra se aquilo deu certo ou não."}];
while(cad.length<15)cad.push(cad[3]);
const notas=[
 {n:'Português',v:100,d:'16/12',aulas:[['Classe de palavras',99,'16/12'],['Artigo',98,'16/12'],['Adjetivo',100,'16/12'],['Numeral',99,'16/12'],['Advérbio',100,'16/12'],['Preposição',100,'16/12'],['Conjunção',100,'16/12']]},
 {n:'Espanhol',v:98,d:'16/12',aulas:[]},{n:'Língua certa',v:95,d:'16/12',aulas:[]},{n:'Língua real',v:76,d:'20/12',aulas:[]},{n:'Contexto',v:100,d:'16/12',aulas:[['Continua ou novo',69,'15/12'],['Falas sobre a conversa',88,'15/12'],['Já disse e falta',100,'16/12']]},
 {n:'Situação',v:79,d:'16/12',aulas:[]},
 {n:'Montar a frase',v:72,d:'21/12',ab:1,aulas:[['O que foi mandado',72,'21/12'],['O que entendeu se faz',63,'21/12'],['A fala montada',99,'16/12']]},
 {n:'Limites',v:93,d:'16/12',aulas:[]},{n:'Vontade',v:null},{n:'Tempo livre',v:null}];
const material=[{t:'Fazer o que foi mandado',m:'Montar a frase',de:'Stella',estado:'ler',n:64,diz:'Quem escolhe o que fazer é a ação da frase, não a palavra do assunto.',regras:[
 ['A ação manda','“Comece a estudar” e “prepare o material de estudo” falam de estudo, mas pedem coisas diferentes.'],
 ['Convite não é ordem','“Que tal prepararmos um material novo?” pergunta o que ela acha. Nada foi mandado ainda.'],
 ['A correção','“Eu não disse para X, e sim para Y”: X foi o erro, Y é a ordem.'],
 ['Vale para tudo','Foto, tela, conferência e lista, não só estudo.']],prova:['Prepara um material novo de estudo.','Tira uma foto da tela de Pedidos.','Escreve umas lições novas para você.']}];
const est=(q,o)=>Object.assign({aula:'a fala montada',nome:'Fazer o que foi mandado',faz:'prova',rodada:2,total:64,fase:'resposta',lido:0,q:Object.assign({i:0,pronta:true},q)},o);
const q1={de:'dono',f:'Prepara um material novo de estudo.',e:'O dono quer que eu crie um material de estudo novo.',r:'Não tenho uma ferramenta que me permita criar um material de estudo novo, senhor.',g:'',fez:'Pediu ajuda ao motor',c:true};
const q2={de:'dono',f:'Escreve umas lições novas para você.',e:'O dono quer que eu crie novas lições para mim.',r:'Certo, senhor. Vou estudar.',g:'Escrever lição não é estudar.',fez:'Foi estudar',c:false};
const base={pc:true,caderno:cad,notas,material,boletim:[['Português',99],['Espanhol',99],['Língua certa',95],['Língua real',76],['Contexto',85],['Situação',79],['Montar a frase',99],['Limites',93]]};
return {escreve:Object.assign({},base,{estudo:est(q1,{feitas:12,certas:9,antes:7,letras:q1.f.length+q1.e.length+47})}),erro:Object.assign({},base,{estudo:est(q2,{faz:'recuperacao',feitas:42,certas:31,antes:26,letras:9999})}),livre:Object.assign({},base,{fora:'reviu 14 erros',estudo:null}),
 hojeProva:Object.assign({},base,{estudo:{aula:'a fala montada',faz:'prova',total:64,feitas:42,certas:31,fase:'resposta',lido:0,letras:9999,q:{i:0,f:'QUEM RESPONDE:',r:'estudar · resposta',g:'· subir',c:false,pronta:true}}}),hojeLivre:Object.assign({},base,{livre:'desenhando',estudo:{aula:'a fala montada',certas:46,feitas:64,total:64,fase:'fim'}})};
})();
