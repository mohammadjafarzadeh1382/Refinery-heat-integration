#plant-level mitigation pathways under accelerated deployment with bio-refinery
mydata = read.csv('D:/refinery cost/Announced Pledges Scenario.csv', sep=",", header=TRUE, na.strings = "")
head(mydata)

mydata[is.na(mydata)] <- 0
for (k in 1:50) {

  aa = mydata[which(mydata$Start.Year <= 2020+k),]
  thresholds <- aa[, 1866] 
  
  a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                  split(aa[, (125+k):175], row(aa)), thresholds), ])
  bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
  which(bb$Refinery=="Mumbai II")
  
  # Define the column range
  cols_to_check <- 390:(390 + k)
  # Apply the function to each column
  if(length(bb$X)==0){bb = bb}else{
    bb[, cols_to_check] <- t(apply(bb[, cols_to_check], 1, function(row) {
      # Identify non-'none' values and their last occurrences
      non_none_values <- row[row != 'none']
      last_occurrences <- rev(duplicated(rev(non_none_values)))
      
      # Set earlier duplicates to 'none'
      row[row != 'none'][last_occurrences] <- 'none'
      return(row)
    }))
  }
  
  filter_rows <- function(row) {
    for (col_index in 390:(390 + k)) {
      if (row[col_index] %in% c('biomassgasification')) {
        if ((k - (col_index - 390)) >= 40) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('PV')) {
        if ((k - (col_index - 390)) >= 40) {
          return(TRUE)
        }
      } else if (row[col_index] == 'eSMRpostcombustionatSMR') {
        if ((k - (col_index - 390)) >= 25) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('postcombustionatutilities')) {
        if ((k - (col_index - 390)) >= 30) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('oxycombustionatutilities')) {
        if ((k - (col_index - 390)) >= 30) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('postcombustionatFCC')) {
        if ((k - (col_index - 390)) >= 30) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('oxycombustionatFCC')) {
        if ((k - (col_index - 390)) >= 30) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('energyefficiency')) {
        if ((k - (col_index - 390)) > 50) {
          return(TRUE)
        }
      } else if (row[col_index] %in% c('biocrude')) {
        if ((k - (col_index - 390)) > 50) {
          return(TRUE)
        }
      }
    }
    return(FALSE)
  }
  bb2 <- bb[apply(bb, 1, filter_rows), ]
  cols <- 390:(390 + k)
  
  bb2 <- bb2[!apply(bb2[, cols], 1, function(row) {
    any(row == "PV") && any(row == "eSMRpostcombustionatSMR")
  }), ]
  
  # Define the range of columns (390 to 390 + k)
  col_range <- 390:(390 + k)
  # Find the last non-"none" column position for each row within the specified column range
  last_non_none_positions <- apply(bb[, col_range], 1, function(row) {
    # Get positions of non-"none" values
    non_none_positions <- which(row != "none")
    
    # Return the maximum position if any non-"none" values exist; otherwise return NA
    if (length(non_none_positions) > 0) {
      return(max(non_none_positions))
    } else {
      return(-10000)
    }
  })
  # Calculate the condition (k - last_non_none_position > column 1866 value)
  condition <- (k - (last_non_none_positions-1)) > (bb[, 1866]-5)
  
  # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
  selected_rows <- bb[condition, ]
  head(mydata$退役次序)
  selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
  selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
  selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
  selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
  selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
  selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
  which(selected_rows4$Refinery=="Mumbai II")
  
  selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  if(k<=20){
    selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 2
    }), ]
    selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
  }else{
    selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
    selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 4
    }), ] 
  }
  selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
  combined_rows <- rbind(bb2, selected_rows)
  combined_unique_rows <- unique(combined_rows)
  b = combined_unique_rows
  
  if (length(b$X) == 0){aaa = mydata} else{
    for (c in 1:length(b$Refinery)){
      
      # Define the dataset f
      g <- as.vector(unlist(b[c,391:(390+k)]))
      f <- unique(g)
      f <- f[f != "none"]
      #Emission reductions from energy efficiency improvement technologies
      EFC = (b[c,230]-b[c,2020])*0.16+b[c,2020]*0.145849923+(0.050329886+0.05692758)*(b[c,231]+b[c,232])
      #Emission reductions from biocrude oil
      BC = b[c,3042]
      if (any(grepl("energyefficiency", g))) {
        #Emission reductions from furnaces and boilers
        PCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC emissions reductions
        PCF = b[c,232]*0.892742534*0.90-b[c,232]*0.892742534*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.892742534*0.99-b[c,232]*0.892742534*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR emission reduction
        ESMRCCS = b[c,231]*0.892742534*0.486+b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]*0.892742534-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]*0.892742534
        SMRCCS = b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      } else {
       
        PCFB = b[c,230]*0.85-b[c,230]*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = b[c,230]*0.87-b[c,230]*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        
        PCF = b[c,232]*0.90-b[c,232]*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.99-b[c,232]*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        
        ESMRCCS = b[c,231]*0.486+b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]
        SMRCCS = b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      }
      
      #Emissions reduction costs of energy efficiency improvement technologies
      CEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
      #Emissions Reduction Costs of Biocrude Oil
      CBC = b[c,2073+k]-b[c,3042+k]
      #Emissions reduction costs of furnaces and boilers
      CPCFB = b[c,440+k]*PCFB
      COCFB = b[c,490+k]*OCFB
      #Emissions reduction costs of furnaces and boilers
      CPCF = b[c,540+k]*PCF
      COCF = b[c,590+k]*OCF
      CESMRCCS = b[c,640+k]*SMRCCS
      CBG = (b[c,690+k]-b[c,3092+k])*b[c,233]
      CSPV = (b[c,740+k]-b[c,3092+k])*b[c,233]
      #Cost per kg of CO2 emission reduction from energy efficiency improvement technologies
      ACEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/EFC/1.03^k
      #Cost of CO2 reduction per kg of bio-crude oil
      ACBC = (b[c,2073+k]-b[c,3042+k])/BC
      #Cost per kg of CO2 emission reduction for furnaces and boilers
      ACPCFB = b[c,440+k]
      ACOCFB = b[c,490+k]
      #FCC's cost per kg of CO2 emission reduction
      ACPCF = b[c,540+k]
      ACOCF = b[c,590+k]
      #Cost of CO2 emission reduction per kg of hydrogenation unit
      ACESMRCCS = ((b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS)/ESMRCCS
      ACBG = CBG/BG
      ACSPV = CSPV/SPV
      
      # Define the datasets
      energyefficiency = c('energyefficiency',CEFC,EFC,0,ACEFC,50)
      biocrude = c('biocrude',CBC,BC,51,ACBC,50)
      postcombustionatutilities = c('postcombustionatutilities',CPCFB,PCFB,102,ACPCFB,30)
      oxycombustionatutilities = c('oxycombustionatutilities',COCFB,OCFB,153,ACOCFB,30)
      postcombustionatFCC = c('postcombustionatFCC',CPCF,PCF,204,ACPCF,30)
      oxycombustionatFCC = c('oxycombustionatFCC',COCF,OCF,255,ACOCF,30)
      eSMRpostcombustionatSMR = c('eSMRpostcombustionatSMR',CESMRCCS,ESMRCCS,306,ACESMRCCS,25)
      biomassgasification = c('biomassgasification',CBG,BG,357,ACBG,40)
      PV = c('PV',CSPV,SPV,408,ACSPV,40)
      dataseta <- data.frame(energyefficiency)
      datasetb <- data.frame(biocrude)
      if(k<=10){datasetc <- data.frame(oxycombustionatutilities)}else{datasetc <- data.frame(postcombustionatutilities, oxycombustionatutilities)}
      datasetd <- data.frame(postcombustionatFCC, oxycombustionatFCC)
      if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification)}else{datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification, PV)}
      datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
      datasete1 <- data.frame(eSMRpostcombustionatSMR,biomassgasification,PV)
      # List of datasetsunique
      if(b[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"){
        if(b[c,232]!=0&b[c,226]<=2050&k<=5){
          datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
        }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
          datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
        }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
          datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
        }else if(b[c,232]==0&b[c,226]>2050&k<=10){
          datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
        }else if(b[c,232]==0&b[c,226]<=2050&k>5){
          datasets <- list(datasetc = datasetc, datasete = datasete)
        }else if(b[c,232]==0&b[c,226]>2050&k>10){
          datasets <- list(datasetc = datasetc, datasete = datasete)
        }else{
          datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
        }
      }else{
        if(k<=20){
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          } 
        }else{
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          } 
        } 
      }
      datasets1 <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc1, datasetd = datasetd, datasete = datasete1)
      non_none_elements <- g[g != "none"]
      positions <- which(g != "none")
      收集 = data.frame(Element = non_none_elements, Position = positions)
      library(dplyr)
      extracted_list <- lapply(datasets1, function(df) df[, names(df) %in% 收集$Element, drop = FALSE])
      年份 <- data.frame(
        Element = unlist(bind_cols(extracted_list)[1,]),
        Year = unlist(bind_cols(extracted_list)[6,])
      )
      if(length(年份)==0){result=c()}else{
        colnames(年份) = c("Element","Year")
        merged_data <- merge(收集, 年份, by = "Element")
        result <- merged_data[(k-merged_data$Position+1) > as.numeric(merged_data$Year), ]}
      # Remove datasets that contain any elements from f
      filtered_datasets <- Filter(function(df) {!any(colnames(df) %in% f)}, datasets)
      if(length(f)==0){
        if(b[c,226]<=2050&k<=5){
          #Statistical Techniques
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #Calculate emission reductions
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #Calculate Cost
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }else if(b[c,226]>2050&k<=10){
          
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
        }else{
          
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          
          max_third_row_dataset <- names(which.max(third_row_values))
          
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }
       
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else if(
        length(unlist(result[1]))!=0
      ){
        g[unlist(result[2])]="none"
        f <- unique(g)
        f <- f[f != "none"]
        technology = c()
        for (i in 1:length(f)) {
          
          # Find datasets containing 'biocrude'
          biocrude_columns <- lapply(datasets1, function(df) {
            if (any(grepl(f[i], df))) {
              return(df[, grepl(f[i], df)])
            }
            return(NULL)
          })
          
          # Filter out NULL elements
          columns <- Filter(Negate(is.null), biocrude_columns)
          
          # Display the datasets containing 'biocrude'
          second_elements <- lapply(columns, function(df) df[2])
          columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
          columns[2:7] <- lapply(columns[2:7], as.numeric)
          
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
        
        fifth_row <- as.numeric(target_dataset[5, ])
        
        min_column_index <- which.min(fifth_row)
        
        min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
       
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
       
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
       
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else{
       
        technology = c()
        for (i in 1:length(f)) {
       
          # Find datasets containing 'biocrude'
          biocrude_columns <- lapply(datasets1, function(df) {
            if (any(grepl(f[i], df))) {
              return(df[, grepl(f[i], df)])
            }
            return(NULL)
          })
          
          # Filter out NULL elements
          columns <- Filter(Negate(is.null), biocrude_columns)
          
          # Display the datasets containing 'biocrude'
          second_elements <- lapply(columns, function(df) df[2])
          columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
          columns[2:7] <- lapply(columns[2:7], as.numeric)
          
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          head(mydata[which(mydata$Refinery == b[c,2]),176:180])
         
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        
        third_row_values <- sapply(filtered_datasets, function(x) {
          if (is.data.frame(x)) {
            return(max(as.numeric(x[3,]), na.rm = TRUE))
          } else {
            return(as.numeric(x[3]))
          }
        })
        
        max_third_row_dataset <- names(which.max(third_row_values))
       
        selected_dataset <- filtered_datasets[[max_third_row_dataset]]
        
        min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
        min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
        
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
       
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }
    }
  }
  if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
  X = aaa[which(aaa[,125+k] > 0),]
  for (x in 1:length(X$Refinery)) {
  
    if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
      
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      
      mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
     
      mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
  
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }else{
      
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      
      if(k==1){
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
       
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
      }else{
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]*
          (aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])/(aaa[which(aaa$Refinery == X[x,2]),2072+k]-aaa[which(aaa$Refinery == X[x,2]),3041+k])
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
       
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
      }
     
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }
  }
}
write.csv(mydata, "D:/refinery cost/accelerated deployment with bio-refinery.csv")