#CCS retrofitting scenario
mydata = read.csv('D:/refinery cost/Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
head(mydata)
mydata[is.na(mydata)] <- 0
for (k in 1:50) {
  #k=20
  aa = mydata[which(mydata$Start.Year <= 2020+k),]
  thresholds <- aa[, 1866]  # 保存第 1866 列的值
  #确保最后一个改造周期无改造技术
  a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                  split(aa[, (125+k):175], row(aa)), thresholds), ])
  bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
  #bb1 = bb
  #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
  # 过滤掉 'none' 的值
  #  non_none_values <- row[row != 'none']
  
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  #  length(unique(non_none_values)) < 5
  #}), ]
  # Define the column range
  cols_to_check <- 390:(390 + k)
  # Apply the function to each column
  #清除掉bb中非none值中重复的最前面的值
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
  #选取bb中生命周期结束的设备，并进行改造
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
  #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
  #bb2[,390:(390+k)] = bb3[,390:(390+k)]
  #选取按照周期本应进行改造的设备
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
  condition <- (k - (last_non_none_positions-1)) > (bb[, 1866])
  
  # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
  selected_rows <- bb[condition, ]
  head(mydata$退役次序)
  selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
  selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
  selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
  selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
  selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
  selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
  # 过滤掉 'none' 的值
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
  combined_rows <- rbind(bb2, selected_rows)
  combined_unique_rows <- unique(combined_rows)
  b = combined_unique_rows
  #b[which(b$Refinery=='Jurong Island I'),]
  if (length(b$X) == 0){aaa = mydata} else{
    for (c in 1:length(b$Refinery)){
      #b[c,]$Final.Type
      #c=7,k=5
      # Define the dataset f
      g <- as.vector(unlist(b[c,391:(390+k)]))
      f <- unique(g)
      f <- f[f != "none"]
      #能源效率提升技术的减排量
      EFC = (b[c,230]-b[c,2020])*0.16+b[c,2020]*0.145849923+(0.050329886+0.05692758)*(b[c,231]+b[c,232])
      #生物原油的减排量
      BC = b[c,3042]
      if (any(grepl("energyefficiency", g))) {
        #熔炉和锅炉的减排量
        PCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.892742534*0.90-b[c,232]*0.892742534*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.892742534*0.99-b[c,232]*0.892742534*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.892742534*0.95-b[c,231]*0.892742534*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]*0.892742534-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]*0.892742534
        SMRCCS = b[c,231]*0.892742534*0.95-b[c,231]*0.892742534*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      } else {
        #熔炉和锅炉的减排量
        PCFB = b[c,230]*0.85-b[c,230]*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = b[c,230]*0.87-b[c,230]*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.90-b[c,232]*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.99-b[c,232]*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.95-b[c,231]*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]
        SMRCCS = b[c,231]*0.95-b[c,231]*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      }
      #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      #能源效率提升技术的减排成本
      CEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
      #生物原油的减排成本
      CBC = b[c,2073+k]-b[c,3042+k]#后续更改
      #熔炉和锅炉的减排成本
      CPCFB = b[c,440+k]*PCFB
      COCFB = b[c,490+k]*OCFB
      #熔炉和锅炉的减排成本
      CPCF = b[c,540+k]*PCF
      COCF = b[c,590+k]*OCF
      #CPCS = b[c,640+k]
      CESMRCCS = b[c,640+k]*SMRCCS
      CBG = (b[c,690+k]-b[c,3092+k])*b[c,233]
      CSPV = (b[c,740+k]-b[c,3092+k])*b[c,233]
      #能源效率提升技术的每kgCO2减排成本
      ACEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/EFC/1.03^k
      #生物原油的每kgCO2减排成本
      ACBC = (b[c,2073+k]-b[c,3042+k])/BC
      #熔炉和锅炉的每kgCO2减排成本
      ACPCFB = b[c,440+k]
      ACOCFB = b[c,490+k]
      #FCC的每kgCO2减排成本
      ACPCF = b[c,540+k]
      ACOCF = b[c,590+k]
      #CPCS = b[c,640+k]
      #加氢装置的每kgCO2减排成本
      ACESMRCCS = b[c,640+k]
      ACBG = CBG/BG
      ACSPV = CSPV/SPV
      #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
      #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
      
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
      if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR)}else{datasete <- data.frame(eSMRpostcombustionatSMR)}
      datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
      datasete1 <- data.frame(eSMRpostcombustionatSMR)
      # List of datasetsunique(mydata[,8])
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
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }else if(b[c,226]>2050&k<=10){
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
        }else{
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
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
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1] %in% colnames(df)))]]
        # 提取第五行，并将其转换为数值类型，排除列名行
        fifth_row <- as.numeric(target_dataset[5, ])
        # 找到第五行中数值最小的那列的索引
        min_column_index <- which.min(fifth_row)
        # 提取该列
        min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else{
        #找到已经使用的技术
        technology = c()
        for (i in 1:length(f)) {
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          head(mydata[which(mydata$Refinery == b[c,2]),176:180])
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        #,"所在技术部署位置"
        # 找到每个dataset的第三行值
        third_row_values <- sapply(filtered_datasets, function(x) {
          if (is.data.frame(x)) {
            return(max(as.numeric(x[3,]), na.rm = TRUE))
          } else {
            return(as.numeric(x[3]))
          }
        })
        # 找到第三行中最大值对应的dataset
        max_third_row_dataset <- names(which.max(third_row_values))
        # 提取该dataset
        selected_dataset <- filtered_datasets[[max_third_row_dataset]]
        # 找到第五行值最小的列
        min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
        min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }
    }
  }
  if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
  X = aaa[which(aaa[,125+k] > 0),]
  for (x in 1:length(X$Refinery)) {
    #x=1
    if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本
      mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
      #减排量
      mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }else{
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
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
        #减排量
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
        #减排量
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
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }
  }
}
write.csv(mydata, "D:/refinery cost/CCS retrofitting scenario for Stated Policy Scenario.csv")


#CCS and clean hydrogen scenario
mydata = read.csv('D:/refinery cost/Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata[is.na(mydata)] <- 0
for (k in 1:50) {
  #k=1
  aa = mydata[which(mydata$Start.Year <= 2020+k),]
  thresholds <- aa[, 1866]  # 保存第 1866 列的值
  #确保最后一个改造周期无改造技术
  a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                  split(aa[, (125+k):175], row(aa)), thresholds), ])
  bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
  #bb1 = bb
  #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
  # 过滤掉 'none' 的值
  #  non_none_values <- row[row != 'none']
  
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  #  length(unique(non_none_values)) < 5
  #}), ]
  # Define the column range
  cols_to_check <- 390:(390 + k)
  # Apply the function to each column
  #清除掉bb中非none值中重复的最前面的值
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
  #选取bb中生命周期结束的设备，并进行改造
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
  #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
  #bb2[,390:(390+k)] = bb3[,390:(390+k)]
  #选取按照周期本应进行改造的设备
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
  condition <- (k - (last_non_none_positions-1)) > (bb[, 1866])
  
  # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
  selected_rows <- bb[condition, ]
  head(mydata$退役次序)
  selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
  selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
  selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
  selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
  selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
  selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
  # 过滤掉 'none' 的值
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
  combined_rows <- rbind(bb2, selected_rows)
  combined_unique_rows <- unique(combined_rows)
  b = combined_unique_rows
  #b[which(b$Refinery=='Jurong Island I'),]
  if (length(b$X) == 0){aaa = mydata} else{
    for (c in 1:length(b$Refinery)){
      #b[c,]$Refinery
      #c=19,k=5
      # Define the dataset f
      g <- as.vector(unlist(b[c,391:(390+k)]))
      f <- unique(g)
      f <- f[f != "none"]
      #能源效率提升技术的减排量
      EFC = (b[c,230]-b[c,2020])*0.16+b[c,2020]*0.145849923+(0.050329886+0.05692758)*(b[c,231]+b[c,232])
      #生物原油的减排量
      BC = b[c,3042]
      if (any(grepl("energyefficiency", g))) {
        #熔炉和锅炉的减排量
        PCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.892742534*0.90-b[c,232]*0.892742534*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.892742534*0.99-b[c,232]*0.892742534*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.892742534*0.486+b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]*0.892742534-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]*0.892742534
        SMRCCS = b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      } else {
        #熔炉和锅炉的减排量
        PCFB = b[c,230]*0.85-b[c,230]*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = b[c,230]*0.87-b[c,230]*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.90-b[c,232]*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.99-b[c,232]*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.486+b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]
        SMRCCS = b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      }
      #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      #能源效率提升技术的减排成本
      CEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
      #生物原油的减排成本
      CBC = b[c,2073+k]-b[c,3042+k]#后续更改
      #熔炉和锅炉的减排成本
      CPCFB = b[c,440+k]*PCFB
      COCFB = b[c,490+k]*OCFB
      #熔炉和锅炉的减排成本
      CPCF = b[c,540+k]*PCF
      COCF = b[c,590+k]*OCF
      #CPCS = b[c,640+k]
      CESMRCCS = (b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS
      CBG = (b[c,690+k]-b[c,3092+k])*b[c,233]
      CSPV = (b[c,740+k]-b[c,3092+k])*b[c,233]
      #能源效率提升技术的每kgCO2减排成本
      ACEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/EFC/1.03^k
      #生物原油的每kgCO2减排成本
      ACBC = (b[c,2073+k]-b[c,3042+k])/BC
      #熔炉和锅炉的每kgCO2减排成本
      ACPCFB = b[c,440+k]
      ACOCFB = b[c,490+k]
      #FCC的每kgCO2减排成本
      ACPCF = b[c,540+k]
      ACOCF = b[c,590+k]
      #CPCS = b[c,640+k]
      #加氢装置的每kgCO2减排成本
      ACESMRCCS = ((b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS)/ESMRCCS
      ACBG = CBG/BG
      ACSPV = CSPV/SPV
      #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
      #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
      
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
      # List of datasetsunique(mydata[,8])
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
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }else if(b[c,226]>2050&k<=10){
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
        }else{
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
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
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1] %in% colnames(df)))]]
        # 提取第五行，并将其转换为数值类型，排除列名行
        fifth_row <- as.numeric(target_dataset[5, ])
        # 找到第五行中数值最小的那列的索引
        min_column_index <- which.min(fifth_row)
        # 提取该列
        min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else{
        #找到已经使用的技术
        technology = c()
        for (i in 1:length(f)) {
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          head(mydata[which(mydata$Refinery == b[c,2]),176:180])
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        #,"所在技术部署位置"
        # 找到每个dataset的第三行值
        third_row_values <- sapply(filtered_datasets, function(x) {
          if (is.data.frame(x)) {
            return(max(as.numeric(x[3,]), na.rm = TRUE))
          } else {
            return(as.numeric(x[3]))
          }
        })
        # 找到第三行中最大值对应的dataset
        max_third_row_dataset <- names(which.max(third_row_values))
        # 提取该dataset
        selected_dataset <- filtered_datasets[[max_third_row_dataset]]
        # 找到第五行值最小的列
        min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
        min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }
    }
  }
  if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
  X = aaa[which(aaa[,125+k] > 0),]
  for (x in 1:length(X$Refinery)) {
    #x=1
    if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本
      mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
      #减排量
      mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }else{
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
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
        #减排量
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
        #减排量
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
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }
  }
}
write.csv(mydata, "D:/refinery cost/CCS and clean hydrogen scenario for Stated Policy Scenario.csv")

#Accerlated deployment scenario
mydata = read.csv('D:/refinery cost/Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
head(mydata)
mydata[is.na(mydata)] <- 0
for (k in 1:50) {
  #k=36
  aa = mydata[which(mydata$Start.Year <= 2020+k),]
  thresholds <- aa[, 1866]  # 保存第 1866 列的值
  #确保最后一个改造周期无改造技术
  a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                  split(aa[, (125+k):175], row(aa)), thresholds), ])
  bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
  #bb1 = bb
  #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
  # 过滤掉 'none' 的值
  #  non_none_values <- row[row != 'none']
  
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  #  length(unique(non_none_values)) < 5
  #}), ]
  # Define the column range
  cols_to_check <- 390:(390 + k)
  # Apply the function to each column
  #清除掉bb中非none值中重复的最前面的值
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
  #选取bb中生命周期结束的设备，并进行改造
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
      } else if (row[col_index] %in% 'eSMRpostcombustionatSMR') {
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
  
  #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
  #bb2[,390:(390+k)] = bb3[,390:(390+k)]
  #选取按照周期本应进行改造的设备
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
  # 过滤掉 'none' 的值
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 2
  }), ]
  selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
    non_none_values <- row[row != 'none' & row != 'energyefficiency']
    length(unique(non_none_values)) < 3
  }), ]
  selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
  combined_rows <- rbind(bb2, selected_rows)
  combined_unique_rows <- unique(combined_rows)
  b = combined_unique_rows
  #b[which(b$Refinery=='Jurong Island I'),]
  if (length(b$X) == 0){aaa = mydata} else{
    for (c in 1:length(b$Refinery)){
      #b[c,]$Final.Type
      #c=7,k=5
      # Define the dataset f
      g <- as.vector(unlist(b[c,391:(390+k)]))
      f <- unique(g)
      f <- f[f != "none"]
      #能源效率提升技术的减排量
      EFC = (b[c,230]-b[c,2020])*0.16+b[c,2020]*0.145849923+(0.050329886+0.05692758)*(b[c,231]+b[c,232])
      #生物原油的减排量
      BC = b[c,3042]
      if (any(grepl("energyefficiency", g))) {
        #熔炉和锅炉的减排量
        PCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.892742534*0.90-b[c,232]*0.892742534*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.892742534*0.99-b[c,232]*0.892742534*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.892742534*0.486+b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]*0.892742534-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]*0.892742534
        SMRCCS = b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      } else {
        #熔炉和锅炉的减排量
        PCFB = b[c,230]*0.85-b[c,230]*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = b[c,230]*0.87-b[c,230]*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.90-b[c,232]*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.99-b[c,232]*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.486+b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]
        SMRCCS = b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      }
      
      #能源效率提升技术的减排成本
      CEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
      #生物原油的减排成本
      CBC = b[c,2073+k]-b[c,3042+k]#后续更改
      #熔炉和锅炉的减排成本
      CPCFB = b[c,440+k]*PCFB
      COCFB = b[c,490+k]*OCFB
      #熔炉和锅炉的减排成本
      CPCF = b[c,540+k]*PCF
      COCF = b[c,590+k]*OCF
      #CPCS = b[c,640+k]
      CESMRCCS = (b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS
      CBG = (b[c,690+k]-b[c,3092+k])*b[c,233]
      CSPV = (b[c,740+k]-b[c,3092+k])*b[c,233]
      #能源效率提升技术的每kgCO2减排成本
      ACEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/EFC/1.03^k
      #生物原油的每kgCO2减排成本
      ACBC = (b[c,2073+k]-b[c,3042+k])/BC
      #熔炉和锅炉的每kgCO2减排成本
      ACPCFB = b[c,440+k]
      ACOCFB = b[c,490+k]
      #FCC的每kgCO2减排成本
      ACPCF = b[c,540+k]
      ACOCF = b[c,590+k]
      #CPCS = b[c,640+k]
      #加氢装置的每kgCO2减排成本
      ACESMRCCS = ((b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS)/ESMRCCS
      ACBG = CBG/BG
      ACSPV = CSPV/SPV
      #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
      #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
      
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
      # List of datasetsunique(mydata[,8])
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
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }else if(b[c,226]>2050&k<=10){
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
        }else{
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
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
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
        # 提取第五行，并将其转换为数值类型，排除列名行
        fifth_row <- as.numeric(target_dataset[5, ])
        # 找到第五行中数值最小的那列的索引
        min_column_index <- which.min(fifth_row)
        # 提取该列
        min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else{
        #找到已经使用的技术
        technology = c()
        for (i in 1:length(f)) {
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          head(mydata[which(mydata$Refinery == b[c,2]),176:180])
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        #,"所在技术部署位置"
        # 找到每个dataset的第三行值
        third_row_values <- sapply(filtered_datasets, function(x) {
          if (is.data.frame(x)) {
            return(max(as.numeric(x[3,]), na.rm = TRUE))
          } else {
            return(as.numeric(x[3]))
          }
        })
        # 找到第三行中最大值对应的dataset
        max_third_row_dataset <- names(which.max(third_row_values))
        # 提取该dataset
        selected_dataset <- filtered_datasets[[max_third_row_dataset]]
        # 找到第五行值最小的列
        min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
        min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }
    }
  }
  if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
  X = aaa[which(aaa[,125+k] > 0),]
  for (x in 1:length(X$Refinery)) {
    #x=1
    if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本
      mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
      #减排量
      mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }else{
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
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
        #减排量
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
        #减排量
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
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }
  }
}
write.csv(mydata, "D:/refinery cost/Accelerated deployment scenario for Stated Policy Scenario.csv")

#bio-refinery scenario
mydata = read.csv('D:/refinery cost/Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
head(mydata)
mydata[is.na(mydata)] <- 0
for (k in 1:50) {
  #k=20
  aa = mydata[which(mydata$Start.Year <= 2020+k),]
  thresholds <- aa[, 1866]  # 保存第 1866 列的值
  #确保最后一个改造周期无改造技术
  a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                  split(aa[, (125+k):175], row(aa)), thresholds), ])
  bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
  #bb1 = bb
  #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
  # 过滤掉 'none' 的值
  #  non_none_values <- row[row != 'none']
  
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  #  length(unique(non_none_values)) < 5
  #}), ]
  # Define the column range
  cols_to_check <- 390:(390 + k)
  # Apply the function to each column
  #清除掉bb中非none值中重复的最前面的值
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
  #选取bb中生命周期结束的设备，并进行改造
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
  #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
  #bb2[,390:(390+k)] = bb3[,390:(390+k)]
  #选取按照周期本应进行改造的设备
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
  condition <- (k - (last_non_none_positions-1)) > (bb[, 1866])
  
  # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
  selected_rows <- bb[condition, ]
  head(mydata$退役次序)
  selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
  selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
  selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
  selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
  selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
  selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
  # 过滤掉 'none' 的值
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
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
  #b[which(b$Refinery=='Jurong Island I'),]
  if (length(b$X) == 0){aaa = mydata} else{
    for (c in 1:length(b$Refinery)){
      #b[c,]$Final.Type
      #c=7,k=5
      # Define the dataset f
      g <- as.vector(unlist(b[c,391:(390+k)]))
      f <- unique(g)
      f <- f[f != "none"]
      #能源效率提升技术的减排量
      EFC = (b[c,230]-b[c,2020])*0.16+b[c,2020]*0.145849923+(0.050329886+0.05692758)*(b[c,231]+b[c,232])
      #生物原油的减排量
      BC = b[c,3042]
      if (any(grepl("energyefficiency", g))) {
        #熔炉和锅炉的减排量
        PCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.892742534*0.90-b[c,232]*0.892742534*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.892742534*0.99-b[c,232]*0.892742534*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.892742534*0.486+b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]*0.892742534-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]*0.892742534
        SMRCCS = b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      } else {
        #熔炉和锅炉的减排量
        PCFB = b[c,230]*0.85-b[c,230]*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = b[c,230]*0.87-b[c,230]*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.90-b[c,232]*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.99-b[c,232]*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.486+b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]
        SMRCCS = b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      }
      #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      #能源效率提升技术的减排成本
      CEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
      #生物原油的减排成本
      CBC = b[c,2073+k]-b[c,3042+k]#后续更改
      #熔炉和锅炉的减排成本
      CPCFB = b[c,440+k]*PCFB
      COCFB = b[c,490+k]*OCFB
      #熔炉和锅炉的减排成本
      CPCF = b[c,540+k]*PCF
      COCF = b[c,590+k]*OCF
      #CPCS = b[c,640+k]
      CESMRCCS = (b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS
      CBG = (b[c,690+k]-b[c,3092+k])*b[c,233]
      CSPV = (b[c,740+k]-b[c,3092+k])*b[c,233]
      #能源效率提升技术的每kgCO2减排成本
      ACEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/EFC/1.03^k
      #生物原油的每kgCO2减排成本
      ACBC = (b[c,2073+k]-b[c,3042+k])/BC
      #熔炉和锅炉的每kgCO2减排成本
      ACPCFB = b[c,440+k]
      ACOCFB = b[c,490+k]
      #FCC的每kgCO2减排成本
      ACPCF = b[c,540+k]
      ACOCF = b[c,590+k]
      #CPCS = b[c,640+k]
      #加氢装置的每kgCO2减排成本
      ACESMRCCS = ((b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS)/ESMRCCS
      ACBG = CBG/BG
      ACSPV = CSPV/SPV
      #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
      #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
      OC = max(ACEFC,ACPCFB,ACOCFB,ACPCF,ACOCF,ACESMRCCS,ACBG,ACSPV)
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
      # List of datasetsunique(mydata[,8])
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
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }else if(b[c,226]>2050&k<=10){
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
        }else{
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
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
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1] %in% colnames(df)))]]
        # 提取第五行，并将其转换为数值类型，排除列名行
        fifth_row <- as.numeric(target_dataset[5, ])
        # 找到第五行中数值最小的那列的索引
        min_column_index <- which.min(fifth_row)
        # 提取该列
        min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else{
        #找到已经使用的技术
        technology = c()
        for (i in 1:length(f)) {
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          head(mydata[which(mydata$Refinery == b[c,2]),176:180])
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        #,"所在技术部署位置"
        # 找到每个dataset的第三行值
        third_row_values <- sapply(filtered_datasets, function(x) {
          if (is.data.frame(x)) {
            return(max(as.numeric(x[3,]), na.rm = TRUE))
          } else {
            return(as.numeric(x[3]))
          }
        })
        # 找到第三行中最大值对应的dataset
        max_third_row_dataset <- names(which.max(third_row_values))
        # 提取该dataset
        selected_dataset <- filtered_datasets[[max_third_row_dataset]]
        # 找到第五行值最小的列
        min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
        min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }
    }
  }
  if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
  X = aaa[which(aaa[,125+k] > 0),]
  for (x in 1:length(X$Refinery)) {
    #x=1
    if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本
      mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
      #减排量
      mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }else{
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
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
        #减排量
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
        #减排量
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
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }
  }
}
write.csv(mydata, "D:/refinery cost/bio-refinery scenario for Stated Policy Scenario.csv")

#Accelerated deployment with bio-refinery
mydata = read.csv('D:/refinery cost/Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
head(mydata)
mydata[is.na(mydata)] <- 0
for (k in 1:50) {
  #k=21
  aa = mydata[which(mydata$Start.Year <= 2020+k),]
  thresholds <- aa[, 1866]  # 保存第 1866 列的值
  #确保最后一个改造周期无改造技术
  a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                  split(aa[, (125+k):175], row(aa)), thresholds), ])
  bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
  which(bb$Refinery=="Mumbai II")
  #bb1 = bb
  #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
  # 过滤掉 'none' 的值
  #  non_none_values <- row[row != 'none']
  
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
  #  length(unique(non_none_values)) < 5
  #}), ]
  # Define the column range
  cols_to_check <- 390:(390 + k)
  # Apply the function to each column
  #清除掉bb中非none值中重复的最前面的值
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
  #选取bb中生命周期结束的设备，并进行改造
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
  #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
  #bb2[,390:(390+k)] = bb3[,390:(390+k)]
  #选取按照周期本应进行改造的设备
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
  # 过滤掉 'none' 的值
  # 获取不重复的非 'none' 值，并检查是否不超过 5 个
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
  #b[which(b$Refinery=='Jurong Island I'),]
  if (length(b$X) == 0){aaa = mydata} else{
    for (c in 1:length(b$Refinery)){
      #b[c,]$Final.Type
      #c=7,k=5
      # Define the dataset f
      g <- as.vector(unlist(b[c,391:(390+k)]))
      f <- unique(g)
      f <- f[f != "none"]
      #能源效率提升技术的减排量
      EFC = (b[c,230]-b[c,2020])*0.16+b[c,2020]*0.145849923+(0.050329886+0.05692758)*(b[c,231]+b[c,232])
      #生物原油的减排量
      BC = b[c,3042]
      if (any(grepl("energyefficiency", g))) {
        #熔炉和锅炉的减排量
        PCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = (b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87-(b[c,230]*0.84+b[c,2020]*0.16-b[c,2020]*0.145849923)*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.892742534*0.90-b[c,232]*0.892742534*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.892742534*0.99-b[c,232]*0.892742534*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.892742534*0.486+b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]*0.892742534-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]*0.892742534
        SMRCCS = b[c,231]*0.892742534*(1-0.486)*0.95-b[c,231]*0.892742534*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      } else {
        #熔炉和锅炉的减排量
        PCFB = b[c,230]*0.85-b[c,230]*0.85*(3.85*0.0673+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
        OCFB = b[c,230]*0.87-b[c,230]*0.87*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
        #FCC的减排量
        PCF = b[c,232]*0.90-b[c,232]*0.90*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        OCF = b[c,232]*0.99-b[c,232]*0.99*(0.01*0.0673+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*0.0673+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
        #SMR的减排量
        ESMRCCS = b[c,231]*0.486+b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
        BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*0.05631*b[c,233]
        SPV = b[c,231]
        SMRCCS = b[c,231]*(1-0.486)*0.95-b[c,231]*(1-0.486)*0.95*(5.97*0.0673+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      }
      #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
      #能源效率提升技术的减排成本
      CEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
      #生物原油的减排成本
      CBC = b[c,2073+k]-b[c,3042+k]#后续更改
      #熔炉和锅炉的减排成本
      CPCFB = b[c,440+k]*PCFB
      COCFB = b[c,490+k]*OCFB
      #熔炉和锅炉的减排成本
      CPCF = b[c,540+k]*PCF
      COCF = b[c,590+k]*OCF
      #CPCS = b[c,640+k]
      CESMRCCS = (b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS
      CBG = (b[c,690+k]-b[c,3092+k])*b[c,233]
      CSPV = (b[c,740+k]-b[c,3092+k])*b[c,233]
      #能源效率提升技术的每kgCO2减排成本
      ACEFC = ((b[c,230]-b[c,2020])*0.16*30.8+b[c,2020]*0.145849923*3.95+(0.050329886*15.6+0.05692758*15.45)*(b[c,231]+b[c,232]))/1000/EFC/1.03^k
      #生物原油的每kgCO2减排成本
      ACBC = (b[c,2073+k]-b[c,3042+k])/BC
      #熔炉和锅炉的每kgCO2减排成本
      ACPCFB = b[c,440+k]
      ACOCFB = b[c,490+k]
      #FCC的每kgCO2减排成本
      ACPCF = b[c,540+k]
      ACOCF = b[c,590+k]
      #CPCS = b[c,640+k]
      #加氢装置的每kgCO2减排成本
      ACESMRCCS = ((b[c,2023+k]-b[c,3092+k])*b[c,233]+b[c,640+k]*SMRCCS)/ESMRCCS
      ACBG = CBG/BG
      ACSPV = CSPV/SPV
      #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
      #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
      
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
      # List of datasetsunique(mydata[,8])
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
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }else if(b[c,226]>2050&k<=10){
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
        }else{
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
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
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
        # 提取第五行，并将其转换为数值类型，排除列名行
        fifth_row <- as.numeric(target_dataset[5, ])
        # 找到第五行中数值最小的那列的索引
        min_column_index <- which.min(fifth_row)
        # 提取该列
        min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }else{
        #找到已经使用的技术
        technology = c()
        for (i in 1:length(f)) {
          #i=1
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
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          head(mydata[which(mydata$Refinery == b[c,2]),176:180])
          #计算成本
          if(columns[1]=='biocrude'){
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else{
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          technology = rbind(technology, columns)
        }
        colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
        #,"所在技术部署位置"
        # 找到每个dataset的第三行值
        third_row_values <- sapply(filtered_datasets, function(x) {
          if (is.data.frame(x)) {
            return(max(as.numeric(x[3,]), na.rm = TRUE))
          } else {
            return(as.numeric(x[3]))
          }
        })
        # 找到第三行中最大值对应的dataset
        max_third_row_dataset <- names(which.max(third_row_values))
        # 提取该dataset
        selected_dataset <- filtered_datasets[[max_third_row_dataset]]
        # 找到第五行值最小的列
        min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
        min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
        #统计技术
        mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
        #计算减排量
        mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算成本
        mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
        #计算总减排量
        mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
          mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
      }
    }
  }
  if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
  X = aaa[which(aaa[,125+k] > 0),]
  for (x in 1:length(X$Refinery)) {
    #x=1
    if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本
      mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
      #减排量
      mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
      mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }else{
      #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
      mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
      #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
      #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
      #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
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
        #减排量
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
        #减排量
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
      #计算总减排量
      mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                      mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                      +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
      #计算总成本
      mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
        +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
    }
  }
}
write.csv(mydata, "D:/refinery cost/accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")

#################################mitigation cost and mitigation potential of oil refinery after the deployment of decarbonization technologies
#CCS retrofitting
mydata = read.csv('D:/refinery cost/CCS retrofitting scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
head(mydata[,2125:2583])
# 将整个数据框中的所有列都转换为数值类型
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type CCS retrofitting scenario for Stated Policy Scenario.csv")
write.csv(newdata6, "D:/refinery cost/emissions cost by country by type CCS retrofitting scenario for Stated Policy Scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country CCS retrofitting scenario for Stated Policy Scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region CCS retrofitting scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions cost by region CCS retrofitting scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions cost by refinery configuration CCS retrofitting scenario for Stated Policy Scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic cost by refinery CCS retrofitting scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by region by configuration type CCS retrofitting scenario for Stated Policy Scenario.csv")

#CCS and clean hydrogen
mydata = read.csv('D:/refinery cost/CCS and clean hydrogen scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
head(mydata[,2125:2583])
# 将整个数据框中的所有列都转换为数值类型
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic cost by country by type CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by region CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by configuration type CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic cost by refinery CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by configuration type CCS and clean hydrogen scenario for Stated Policy Scenario.csv")

#Accelerated deployment
mydata = read.csv('D:/refinery cost/Accelerated deployment scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
head(mydata[,2125:2583])
# 将整个数据框中的所有列都转换为数值类型
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type Accelerated deployment scenario for Stated Policy Scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic costs by country by type Accelerated deployment scenario for Stated Policy Scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country Accelerated deployment scenario for Stated Policy Scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region Accelerated deployment scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region Accelerated deployment scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type ealynewresultCCShydrogen for Stated Policy Scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic costs by refinery Accelerated deployment scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region and configuration type Accelerated deployment scenario for Stated Policy Scenario.csv")

#Bio-refinery
mydata = read.csv('D:/refinery cost/bio-refinery scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
head(mydata[,2125:2583])
# 将整个数据框中的所有列都转换为数值类型
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country and type bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic costs by country and type bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region bio-refinery scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region bio-refinery scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type bio-refinery scenario for Stated Policy Scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic costs by refinery bio-refinery scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type bio-refinery scenario for Stated Policy Scenario.csv")


#Acclerated deployment with bio-refinery
mydata = read.csv('D:/refinery cost/accelerated deployment with bio-refinery scenario for Stated Policy Scenariocsv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
head(mydata[,2125:2583])
# 将整个数据框中的所有列都转换为数值类型
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic costs by country by type accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic costs by refinery accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cosys by region by configuration type accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")


#################################increase cost of oil refinery after the deployment of decarbonization technologies
#CCS retrofitting
mydata1 = read.csv('D:/refinery cost/CCS retrofitting scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for CCS retrofitting scenario for Stated Policy Scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for CCS retrofitting scenario for Stated Policy Scenario.csv")

#CCS and clean hydrogen
mydata1 = read.csv('D:/refinery cost/CCS and clean hydrogen scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for CCS and clean hydrogen scenario for Stated Policy Scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for CCS and clean hydrogen scenario for Stated Policy Scenario.csv")

#Bio-refinery
mydata1 = read.csv('D:/refinery cost/bio-refinery scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for bio-refinery scenario for Stated Policy Scenario.csv")




#Accelerated deployment
mydata1 = read.csv('D:/refinery cost/Accelerated deployment scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for Accelerated deployment scenario for Stated Policy Scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for Accelerated deployment scenario for Stated Policy Scenario.csv")



#Acclerated deployment with bio-refinery
mydata1 = read.csv('D:/refinery cost/accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv")