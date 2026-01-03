/*
function vishnu(name){
    console.log("Hello"+name);
}
vishnu("wilson");  */

/*function add(a,b){
    return a+b;
}
console.log(add(5,6)); */

/*function hi(name){
    return("i am "+name);
}
let name="vishnu";
console.log(hi(name));*/
/*
function calculate(a,b,operation){
    switch(operation){
        case "add":
            return a+b;
        case "sub":
            return a-b;
        case "mul":
            return a*b;
    }
}
n1=Number(prompt("Enter the 1st nums"))
n2=Number(prompt("enter thr 2 nums"))
n3=prompt("op")
console.log(calculate(n1,n2,n3));
*/
const i=function hi(){
    console.log("This is normal function");
}
i()

let xy=()=>{
    console.log("This is the arrow function");
}
xy();
const add = (a, b) =>{
    return a + b;
}

console.log(add(1, 1));