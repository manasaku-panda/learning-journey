/*
{
  var a = 10;
  let b = 20;
  const c = 30;
}

console.log(a);
console.log(b);//error
console.log(c);//error Block scope
*/

/*
let age = 25;

{
  let age = 30; 
  console.log(age); //30
}

console.log(age); //25
*/

/*
console.log(a);

const a = 10; //Cannot access 'a' before initialization
*/


/*
//closures
function counter() {
  let count = 0;

  return {
    increment() {
      count++;
      console.log(count);
    },

    decrement() {
      count--;
      console.log(count);
    }
  };
}

const c = counter();

c.increment();
c.increment();
c.decrement();
*/

/*
//Closure + loop

// For var is a variable is declared once and will share same memory for 3 increment that is why 
for (var i = 0; i < 3; i++) {
  setTimeout(() => {
    console.log(i); //3,3,3
  }, 0);
} 
*/

for (let i = 1; i <= 5; i++) {
  setTimeout(() => {
    console.log(i);
  }, 100);
}