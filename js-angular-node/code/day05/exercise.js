/*
Exercise 1: Set Output Prediction
Predict both outputs.
Explain what happens when duplicate values are added.
*/
const numbers = new Set([1, 2, 2, 3, 4, 4]);

numbers.add(5);
numbers.add(2);

console.log(numbers.size);
console.log([...numbers]);

/*
Exercise 2: Set Methods

Predict the output.
Explain delete(), add(), and has().
*/

const skills = new Set(["Angular", "React", "Node"]);

skills.delete("React");
skills.add("Python");

console.log(skills.has("React"));
console.log(skills.has("Python"));
console.log(skills.size);

// Exercise 3: Map Output Prediction

const users = new Map();

users.set(1, "Manasa");
users.set(2, "Rahul");
users.set(1, "Priya");

console.log(users.size); //2
console.log(users.get(1)); //priya
console.log(users.has(3)); //false

/*
Exercise 4: Remove Duplicates
Remove duplicate job IDs.
Return an array.
Use Set.
*/

const jobIds = [101, 102, 103, 101, 104, 102];

function removeDuplicates(jobIds) {
  const res = new Set(jobIds)
  return [...res];
}

result = removeDuplicates(jobIds)
console.log(result);

/*
Exercise 5: Map Grouping (Backend Scenario)
Use Map.
Group jobs by company.
Each company should have an array of its jobs.
Return the Map.
Think about has(), get(), set(), and push().
*/

const jobs = [
  { id: 1, company: "Google" },
  { id: 2, company: "Microsoft" },
  { id: 3, company: "Google" },
  { id: 4, company: "Amazon" },
  { id: 5, company: "Microsoft" }
];

function groupJobsByCompany(jobs) {
    const ordered = new Map();

    for (const job of jobs) {

        const isexist = ordered.has(job.company);

        if (!isexist) {
            ordered.set(job.company, []);
        } 
        const companyJobs = ordered.get(job.company)
        companyJobs.push(job)
    }

    return ordered;
}


console.log(groupJobsByCompany(jobs))


/*
Exercise 6: Intermediate Interview Challenge
Predict the output.
Explain how JavaScript compares objects inside a Set.
*/

const obj1 = { id: 1 };
const obj2 = { id: 1 };

const unique = new Set();

unique.add(obj1);
unique.add(obj2);

console.log(unique.size); //Both objects are different and have different memory locations, so Set treats them as different values.


const unique1 = new Set();

unique1.add(obj1);
unique1.add(obj1);
unique1.add({ id: 1 });

console.log(unique1.size);

