#################################retirement and new refinery of Stated Policy########################
mydata = read.csv('D:/refinery cost/Stated Policy.csv',
                  sep = ",", header = TRUE, na.strings = "")
head(mydata)
l = c(0)

for (m in 1:50) {
  # m = 6
  if (length(l) == 1) {
    O = mydata
  } else {
    O = mydata[-l, ]
  }
  
  for (z in 1:12) {
    a = O[which(O$Start.Year <= 2020 + m & O$序号 == z), ]
    if (nrow(a) == 0) next  # Preventing errors when there is no data
    
    total_cap = sum(a$Plants.Refining.capacity.2020, na.rm = TRUE) / 1000
    target    = a[1, 21 + m]
    
    ## Sort + Remove NA
    b = a
    b$Start.Year
    c = b[order(b[, 11], b[, 9]), ]
    
    ## Number of new projects this year with a standardized capacity of NA (kk)
    kk = length(mydata[which(mydata$序号 == z &
                               is.na(mydata$Plants.Refining.capacity.2020) &
                               mydata$Start.Year == 2020 + m),
                       122 + m])
    
    # First, copy the "baseline value" of this type (refinery type z) in years <= the current year to column 122+m.
    g = mydata[which(mydata$Start.Year <= 2020 + m & mydata$序号 == z), ]$Plants.Refining.capacity.2020
    mydata[which(mydata$Start.Year <= 2020 + m & mydata$序号 == z), 122 + m] = g
    
    # === Scenario 1: Total Capacity >= Target Value ===
    if (total_cap >= target) {
      d = total_cap
      n = 1
      picked_idx = c()
      
      # Continue selecting as long as d is still greater than the target or kk rows haven't been selected yet.
      # Simultaneously limit n to no more than c rows.
      while ((d > target || n <= kk) && n <= nrow(c)) {
        picked_idx = c(picked_idx, n)
        d = d - c$Plants.Refining.capacity.2020[n] / 1000
        n = n + 1
      }
      
      if (length(picked_idx) > 0) {
        f = c[picked_idx, ]
        
        # The 122+m column of these refinements is set to 0 for this year and recorded in l.
        # Subsequent years will continue to be set to 0 (because mydata[l, 122+m] = 0 every year).
        for (k in 1:nrow(f)) {
          j = which(mydata$Refinery == f$Refinery[k])
          l = c(l, j)
        }
      }
      
      # All previously selected rows (122+m) will now have a value of 0 in columns 122+m for this year.
      mydata[l, 122 + m] = 0
      
      # Allocate surplus capacity to NA projects from that year
      idx_na_year = which(mydata$序号 == z &
                            is.na(mydata$Plants.Refining.capacity.2020) &
                            mydata$Start.Year == 2020 + m)
      if (length(idx_na_year) >= 1) {
        add_val = (target - sum(mydata[which(mydata$序号 == z), 122 + m],
                                na.rm = TRUE) / 1000) /
          length(idx_na_year)
        mydata[idx_na_year, 122 + m] = add_val
        mydata[idx_na_year, 14]      = add_val
      }
      
      # === Scenario 2: Total Capacity < Target Value ===
    } else {
      n = 1
      picked_idx = c()
      
      # If n <= kk, select kk items sequentially from the sorted c.
      while (n <= kk && n <= nrow(c)) {
        picked_idx = c(picked_idx, n)
        n = n + 1
      }
      
      if (length(picked_idx) > 0) {
        f = c[picked_idx, ]
        
        # Adding 'l' to these rows indicates that the value will be 0 starting from this year and thereafter.
        for (k in 1:nrow(f)) {
          j = which(mydata$Refinery == f$Refinery[k])
          l = c(l, j)
        }
      }
      
      # For all rows in line l, set column 122+m for this year to 0 (and continue to set it to 0 for subsequent years).
      mydata[l, 122 + m] = 0
      
      # Allocate the remaining capacity to NA projects in the same year (using the same formula as above).
      idx_na_year = which(mydata$序号 == z &
                            is.na(mydata$Plants.Refining.capacity.2020) &
                            mydata$Start.Year == 2020 + m)
      if (length(idx_na_year) >= 1) {
        add_val = (target - sum(mydata[which(mydata$序号 == z), 122 + m],
                                na.rm = TRUE) / 1000) /
          length(idx_na_year)
        mydata[idx_na_year, 122 + m] = add_val
        mydata[idx_na_year, 14]      = add_val
      }
    }
  }
}
mydata[, 123:172][is.na(mydata[, 123:172])] <- 0
write.csv(mydata, "D:/refinery cost/Capacity of Stated Policy from 2021 to 2070.csv")

df <- read.csv("D:/refinery cost/Capacity of Stated Policy from 2021 to 2070.csv",
               header = TRUE, sep = ",", na.strings = "")
head(df)
years <- 2021:2070

for (y in years) {
  runs_col <- paste0("Refining.runs.", y,"..Stated.Policy.")
  cap_col  <- paste0("Plants.Refining.capacity.", y)
  new_col  <- paste0("ratio_", y) 
  
  for (z in 1:12) {
    df[[new_col]][which(df$序号==z)] = df[[runs_col]][which(df$序号==z)] * df[[cap_col]][which(df$序号==z)]/sum(df[[cap_col]][which(df$序号==z)])
  }
}
y =2020
runs_col <- paste0("Refining.runs.", y,"..Stated.Policy.")
cap_col  <- paste0("Plants.Refining.capacity.", y)
new_col  <- paste0("ratio_", y) 

for (z in 1:12) {
  df[[new_col]][which(df$序号==z&df$Start.Year>2020)] = 0
  df[[new_col]][which(df$序号==z&df$Start.Year<=2020)] = df[[runs_col]][which(df$序号==z&df$Start.Year<=2020)] * df[[cap_col]][which(df$序号==z&df$Start.Year<=2020)]/sum(df[[cap_col]][which(df$序号==z&df$Start.Year<=2020)])
}
df[[new_col]] = as.numeric(df[[new_col]])
write.csv(df, "D:/refinery cost/runs of Stated Policy from 2020 to 2070.csv")



#################################retirement and new refinery of Announced Pledges########################
mydata = read.csv('D:/refinery cost/Announced Pledges.csv',
                  sep = ",", header = TRUE, na.strings = "")
head(mydata)
l = c(0)

for (m in 1:50) {
  # m = 6
  if (length(l) == 1) {
    O = mydata
  } else {
    O = mydata[-l, ]
  }
  
  for (z in 1:12) {
    a = O[which(O$Start.Year <= 2020 + m & O$序号 == z), ]
    if (nrow(a) == 0) next
    
    total_cap = sum(a$Plants.Refining.capacity.2020, na.rm = TRUE) / 1000
    target    = a[1, 21 + m]
    

    b = a
    b$Start.Year
    c = b[order(b[, 11], b[, 9]), ]
    c = c[which(c$Start.Year<2021), ]

    kk = length(mydata[which(mydata$序号 == z &
                               is.na(mydata$Plants.Refining.capacity.2020) &
                               mydata$Start.Year == 2020 + m),
                       122 + m])
    
    g = mydata[which(mydata$Start.Year <= 2020 + m & mydata$序号 == z), ]$Plants.Refining.capacity.2020
    mydata[which(mydata$Start.Year <= 2020 + m & mydata$序号 == z), 122 + m] = g

    if (total_cap >= target) {
      d = total_cap
      n = 1
      picked_idx = c()

      while ((d > target || n <= kk) && n <= nrow(c)) {
        picked_idx = c(picked_idx, n)
        d = d - c$Plants.Refining.capacity.2020[n] / 1000
        n = n + 1
      }
      
      if (length(picked_idx) > 0) {
        f = c[picked_idx, ]

        for (k in 1:nrow(f)) {
          j = which(mydata$Refinery == f$Refinery[k])
          l = c(l, j)
        }
      }

      mydata[l, 122 + m] = 0

      idx_na_year = which(mydata$序号 == z &
                            is.na(mydata$Plants.Refining.capacity.2020) &
                            mydata$Start.Year == 2020 + m)
      if (length(idx_na_year) >= 1) {
        add_val = (target - sum(mydata[which(mydata$序号 == z), 122 + m],
                                na.rm = TRUE) / 1000) /
          length(idx_na_year)
        mydata[idx_na_year, 122 + m] = add_val
        mydata[idx_na_year, 14]      = add_val
      }

    } else {
      n = 1
      picked_idx = c()

      while (n <= kk && n <= nrow(c)) {
        picked_idx = c(picked_idx, n)
        n = n + 1
      }
      
      if (length(picked_idx) > 0) {
        f = c[picked_idx, ]

        for (k in 1:nrow(f)) {
          j = which(mydata$Refinery == f$Refinery[k])
          l = c(l, j)
        }
      }
      
      mydata[l, 122 + m] = 0

      idx_na_year = which(mydata$序号 == z &
                            is.na(mydata$Plants.Refining.capacity.2020) &
                            mydata$Start.Year == 2020 + m)
      if (length(idx_na_year) >= 1) {
        add_val = (target - sum(mydata[which(mydata$序号 == z), 122 + m],
                                na.rm = TRUE) / 1000) /
          length(idx_na_year)
        mydata[idx_na_year, 122 + m] = add_val
        mydata[idx_na_year, 14]      = add_val
      }
    }
  }
}
mydata[, 123:172][is.na(mydata[, 123:172])] <- 0
write.csv(mydata, "D:/refinery cost/Capacity of Announced Pledges from 2021 to 2070.csv")

df <- read.csv("D:/refinery cost/Capacity of Announced Pledges from 2021 to 2070.csv",
               header = TRUE, sep = ",", na.strings = "")
head(df)
years <- 2021:2070

for (y in years) {
  runs_col <- paste0("Refining.runs.", y,"..Announced.Pledges.")
  cap_col  <- paste0("Plants.Refining.capacity.", y)
  new_col  <- paste0("ratio_", y)
  
  for (z in 1:12) {
    df[[new_col]][which(df$序号==z)] = df[[runs_col]][which(df$序号==z)] * df[[cap_col]][which(df$序号==z)]/sum(df[[cap_col]][which(df$序号==z)])
  }
}
y =2020
runs_col <- paste0("Refining.runs.", y,"..Announced.Pledges.")
cap_col  <- paste0("Plants.Refining.capacity.", y)
new_col  <- paste0("ratio_", y)

for (z in 1:12) {
  df[[new_col]][which(df$序号==z&df$Start.Year>2020)] = 0
  df[[new_col]][which(df$序号==z&df$Start.Year<=2020)] = df[[runs_col]][which(df$序号==z&df$Start.Year<=2020)] * df[[cap_col]][which(df$序号==z&df$Start.Year<=2020)]/sum(df[[cap_col]][which(df$序号==z&df$Start.Year<=2020)])
}
df[[new_col]] = as.numeric(df[[new_col]])
write.csv(df, "D:/refinery cost/runs of Announced Pledges from 2020 to 2070.csv")
