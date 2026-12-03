use std::fs;

fn main() {
    let input = fs::read_to_string("inputs/day03.txt").expect("Not found");
    // println!("{}", input);

    println!("Part 1: {}", part1(&input));
}

fn check_if_cube(trees_in_line: &[usize], grid: &[&str], line_idx: usize) -> usize {
    if trees_in_line.len() < 2 {
        return 0;
    }

    let mut cubes_found = 0;

    for i in 0..trees_in_line.len() - 1 {
        for j in (i + 1)..trees_in_line.len() {
            let col1 = trees_in_line[i];
            let col2 = trees_in_line[j];
            let distance = col2 - col1;
            let target_row = line_idx + distance;

            if target_row < grid.len() {
                let row_bytes = grid[target_row].as_bytes();
                if col2 < row_bytes.len()
                    && row_bytes[col1] == b'#'
                    && row_bytes[col2] == b'#'
                {
                    cubes_found += 1;
                }
            }
        }
    }

    cubes_found
}

fn part1(input: &str) -> usize {
    let tree_map_split = input.split('\n').collect::<Vec<_>>();
    let mut cubes_found = 0;

    // iterate of string input.lines() würde auch was machen
    for tree_idx in 0..tree_map_split.len() - 1 {
        let mut tree_in_line = Vec::new(); // sonst wenn mit speicher Vec::with_capacity(100); oder vec![]
        for (char_idx, ch) in tree_map_split[tree_idx].chars().enumerate() {
            if ch == '#' {
                tree_in_line.push(char_idx);
            }
        }
        cubes_found += check_if_cube(&tree_in_line, &tree_map_split, tree_idx);
    }
    cubes_found
}