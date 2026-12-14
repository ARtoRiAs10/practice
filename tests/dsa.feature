Feature: DSA practice library behaviour
  As a learner practising algorithms
  I want correct, predictable implementations
  So that I can study complexity without fighting bugs

  Scenario: Sorting orders shuffled numbers
    Given the numbers 5, 2, 9, 1, 7
    When I sort them with quick sort
    Then the result is 1, 2, 5, 7, 9

  Scenario: Binary search finds a present target
    Given the sorted numbers 1, 3, 5, 7, 9
    When I binary search for 7
    Then the index is 3

  Scenario: Shortest path avoids the expensive direct edge
    Given a weighted graph where A to D direct costs 10 and A-B-D costs 4
    When I compute the shortest path from A to D
    Then the path goes through B

  Scenario: Stack is last-in first-out
    Given a stack with 1 then 2 pushed
    When I pop once
    Then the popped value is 2

  Scenario: Classifier recommends segment tree for range queries
    Given the problem text "many range sum queries with point updates"
    When I classify the problem
    Then the recommendation mentions Segment tree

  Scenario: Bubble sort trace ends sorted
    Given the numbers 5, 2, 9, 1
    When I trace bubble sort
    Then the final trace snapshot is sorted
