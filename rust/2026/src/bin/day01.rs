use std::{fs};
use std::collections::HashMap;

fn main() {
    // let input = include_str!("../../inputs/day01.txt");  entspannter inport 
    let input = fs::read_to_string("inputs/day01.txt").expect("Not found");
    // println!("{}", input)

    println!("Part 1: {}", part1(&input));
    println!("Part 2: {}", part2(&input));
    println!("Other way P1: {}", other_way_without_hashmap_part1(&input));
    println!("Other way P2: {}", other_way_without_hashmap_part2(&input));
}

fn part1(input: &str) -> usize {
    let mut container_hashmap = HashMap::new();
    for i in input.lines() {
        let i = i.parse::<usize>().unwrap();
        // let i: usize = text.parse().unwrap();
        *container_hashmap.entry(i).or_insert(0) += 1;
    }

    let mut sorted_hashmap: Vec<_> = container_hashmap.iter().collect();
    sorted_hashmap.sort_by(|a, b| b.1.cmp(a.1));  // cmp ist Vergleiche den Value von b mit dem Value von a und gibt zurück, ob der erste kleiner, gleich oder größer ist.

    let id_result = sorted_hashmap[0].0 * sorted_hashmap[1].0 * sorted_hashmap[2].0;
    id_result
    // todo!()
    // 0 
    
}

fn part2(input: &str) -> usize {
    let mut container_hashmap = HashMap::new();
    for i in input.lines() {
        let i = i.parse::<usize>().unwrap();
        // let i: usize = text.parse().unwrap();
        *container_hashmap.entry(i).or_insert(0) += 1;
    }

    let mut sorted_hashmap: Vec<_> = container_hashmap.iter().collect();
    sorted_hashmap.sort_by(|a, b| a.1.cmp(b.1));  // cmp ist Vergleiche den Value von b mit dem Value von a und gibt zurück, ob der erste kleiner, gleich oder größer ist.

    let id_result = sorted_hashmap[0].0 * sorted_hashmap[1].0 * sorted_hashmap[2].0;
    id_result
    // todo!()
    // 0 
    
}



fn other_way_without_hashmap_part1(input: &str) -> usize {
    // let mut id_a = vec![0,0];
    // let mut id_b = Vec::new();
    // id_b.push(0);
    // id_b.push(0);
    // let v = Vec::from([0, 0]);
    let mut top3 = [(0usize, 0usize); 3];
    
    let mut sort_input = input
        .lines()                                  // Zeilen aus input holen
        .map(|x| x.parse::<usize>().unwrap())     // jede Zeile x in eine Zahl umwandeln
        .collect::<Vec<usize>>();                 // alle Zahlen in einen Vec sammeln
    sort_input.sort();          // sortieren, damit gleiche Zahlen zusammenliegen von klein nach groß
    sort_input.reverse();
    // sort_input.sort_by(|a, b| b.cmp(a)); das wäre die andere Möglichkeit, um in absteigender Reihenfolge zu sortieren

    let mut curr_number = sort_input[0];
    let mut count_curr_number = 0;

    for i in sort_input {
        if i == curr_number {
            count_curr_number += 1;
        } else {
            if (count_curr_number, curr_number) > top3[0] {
                top3[0] = (count_curr_number, curr_number);
                top3.sort(); 

            }
            curr_number = i;
            count_curr_number = 1;
        }
    }

    if (count_curr_number, curr_number) > top3[0] {
        top3[0] = (count_curr_number, curr_number);
    }

    top3[0].1 * top3[1].1 * top3[2].1
}





fn other_way_without_hashmap_part2(input: &str) -> usize {
    // let mut id_a = vec![0,0];
    // let mut id_b = Vec::new();
    // id_b.push(0);
    // id_b.push(0);
    // let v = Vec::from([0, 0]);
    let mut top3 = [(usize::MAX, usize::MAX); 3];  // groß 64bit cs also 2^64-1

    let mut sort_input = input
        .lines()                                  // Zeilen aus input holen
        .map(|x| x.parse::<usize>().unwrap())     // jede Zeile x in eine Zahl umwandeln
        .collect::<Vec<usize>>();                 // alle Zahlen in einen Vec sammeln
    sort_input.sort();          // sortieren, damit gleiche Zahlen zusammenliegen von klein nach groß
    sort_input.reverse();
    // sort_input.sort_by(|a, b| b.cmp(a)); das wäre die andere Möglichkeit, um in absteigender Reihenfolge zu sortieren

    let mut curr_number = sort_input[0];
    let mut count_curr_number = 0;

    for i in sort_input {
        if i == curr_number {
            count_curr_number += 1;
        } else {
            if (count_curr_number, curr_number) < top3[2] {
                top3[2] = (count_curr_number, curr_number);
                top3.sort(); 
                // top3.reverse();  // reverse damit die kleinste Zahl an der ersten Stelle ist aber wir machen top3[2]

            }
            curr_number = i;
            count_curr_number = 1;
        }
    }

    if (count_curr_number, curr_number) < top3[2] {
        top3[2] = (count_curr_number, curr_number);
    }

    top3[0].1 * top3[1].1 * top3[2].1
}