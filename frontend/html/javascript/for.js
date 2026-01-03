/*
for (let i = 1; i <= 5; i++) {
    console.log(i);
}
*/
/*let a=10;
do{
    console.log(a);
    a=a-2
}while(a>=1);
*/

/*let marks=[10,10,10,10];
t=0
for (let i=0;i<marks.length;i++){
    t=t+marks[i]
}
console.log(t/4)*/

//if for switch
let a=[10,20,30];
for (let i=0;i<a.length;i++){
    let result;
    if (a[i]%2==0){
        result="even";
    }
    else{
        result="odd";
    }
    switch(result){
        case "even":
            console.log(a[i]);
            break;
        case "odd":
            console.log(a[i]);
            break;
    }
}