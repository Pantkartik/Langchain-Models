langchain open source framework which help to make pipelines for the llm ya model for our app 


langchain -> llms

model_
1. language model ( t2s s2t , image to text ,vice versa)
2. embedding model ( )

example - "how is the whetehr today"
fetch(wather.akjdak)

today whetehr -> delhi,chennai ,----  , model hallunicate randomly koi sa whether suggest 

tokenize-> 
embedding _ 

text-> embedding models prebuilt -> vector[]-> vector db 

database vectordb -> semantic search 

> 1000 pages jisme multi temperature day 10 kya temp. 
> 1000 pages embed vector db 1000 vector[10]
> query -> how is the whetehr today -> embed -> [10] -> quer

brain -> llms(context search user defination + semantic search )-> output 
intial -> llms 

chatmodalai -> 
closed chat model, open source chat 

1. llms 

llms simple query -> text -> string -> o/p 
propblem -> configuration not possible to the scale customise 

2. chat model 

text -> embed (query )
context(pdf) -> embed 

vectorized embedding inko compare krega or -> generation 

1. doc loader _<pdf loading>
2. spil pages -> 1000 pages -> 1 pages * 1000 -> embedding 
3. embedding model_> pages .context -> vectorize
4. query -> find the address of x person in the pdf 
5. query -> emberd() _ modal embed vector 
6. vector db -> pages embed vectpr store 
7. sematic search -> context search -> keyword nahi hota 
brain ( llm _ context + generation user kya kehna chata hai + query queryoes )

genertae result 


// llms -> langchain _< legacy code >

// langchain _> diversity in the code 

> codeing in _> js ( javascript ya phit python frame )
> python frame langchain 
> pipeline better design _


chain _>> 

text -> model_> output -> image 

text-> embed-> vectordb->llm(image convertion  deep learing )

chain -> the o/p of 1 llm is forethore transfer to the next  llm 

llm 1 -> op woh llm2 input -> score of hallunication / chance of data loss kam ho jae 

