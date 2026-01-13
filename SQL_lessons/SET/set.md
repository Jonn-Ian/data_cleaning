# example datasets:
    table 1 | table 2
        --------|----------       
        country | country      
        --------|----------       
        India   | India      
        Nepal   | Nepal   
        China   | China
        China   | Nigeria


# UNION
    UNION merged the table removing the duplicates
    if we use the UNION, the output will be:

    ``` sql
    SELECT country FROM table_1
    UNION
    SELECT country FROM table_2;
    ```

    RESULTS:
    --------|      
    country |    
    --------|
    India   |     
    Nepal   |
    China   |
    Nigeria |

# UNION ALL
    UNION ALL merged all the values with the duplicates

    ``` sql
    SELECT country FROM table_1
    UNION ALL
    SELECT country FROM table_2;
    ```

    RESULTS:
    --------|      
    country |    
    --------|
    India   |     
    India   |
    Nepal   |
    Nepal   |
    China   |
    China   |
    China   |
    Nigeria |


# INTERSECT
    INTERSECT shows only the value that both appeared in both tables

    ``` sql
    SELECT country FROM table_1
    INTERSECT
    SELECT country FROM table_2;
    ```

    RESULTS:
        --------|      
        country |    
        --------|
        India   |     
        Nepal   |
        China   |

# EXCEPT
    EXCEPT is the opposite of the INTERSECT, while INTERSECT shows the value that
    have on both tables, EXCEPT only shows the value that does not have a pair on the other tables.

    make sure the table are on the right track, if the first table don't have the pair on the second table, the system will show the first table value that don't have in second table.

    vice verse, if table 1 have all the pairs at table 2, then there's nothing to show.

     ``` sql
    SELECT country FROM table_2
    EXCEPT
    SELECT country FROM table_1;
    ```

    RESULTS:
        country|
        -------|
        Nigeria|