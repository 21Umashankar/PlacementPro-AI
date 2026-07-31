function createTagInput(config){

const input=document.getElementById(config.inputId);
const container=document.getElementById(config.containerId);
const suggestions=document.getElementById(config.suggestionsId);

let data=[];
let selected=[];

fetch(config.dataFile)
.then(res=>res.json())
.then(json=>{
data=json;
});

input.addEventListener("focus", function(){
    if (input.value.trim() !== "") {
        const text = input.value.toLowerCase();
        const matches = data.filter(item => item.toLowerCase().includes(text) && !selected.includes(item));
        showSuggestions(matches);
    }
});

input.addEventListener("input",function(){

const text=input.value.toLowerCase();

if(text===""){
suggestions.style.display="none";
return;
}

const matches=data.filter(item=>
item.toLowerCase().includes(text)&&!selected.includes(item)
);

showSuggestions(matches);

});

input.addEventListener("keydown", function(event){
    if (event.key === "Enter") {
        event.preventDefault();
        const text = input.value.trim();
        if (text) {
            addTag(text);
        }
    }
});

function showSuggestions(matches){

suggestions.innerHTML="";

if(matches.length===0){
suggestions.style.display="none";
return;
}

suggestions.style.display="block";

matches.forEach(item=>{

const div=document.createElement("div");
div.className="suggestion-item";
div.innerText=item;

div.onclick=function(){
addTag(item);
};

suggestions.appendChild(div);

});

}

function addTag(item){

const cleanItem = item.trim();
if (!cleanItem || selected.includes(cleanItem)) return;

selected.push(cleanItem);

const tag=document.createElement("span");
tag.className="badge bg-primary me-2 mb-2";
tag.innerHTML=cleanItem+" ✕";

tag.onclick=function(){
selected=selected.filter(x=>x!==cleanItem);
tag.remove();
};

container.insertBefore(tag,input);

input.value="";
suggestions.innerHTML="";
suggestions.style.display="none";
input.focus();

}

}

createTagInput({
inputId:"skillInput",
containerId:"skills-container",
suggestionsId:"skillSuggestions",
dataFile:"/static/data/skills.json"
});

createTagInput({
inputId:"interestInput",
containerId:"interests-container",
suggestionsId:"interestSuggestions",
dataFile:"/static/data/interests.json"
});