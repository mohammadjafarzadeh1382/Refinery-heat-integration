package org.refineryresearch.audit;

import com.healthmarketscience.jackcess.Column;
import com.healthmarketscience.jackcess.Database;
import com.healthmarketscience.jackcess.DatabaseBuilder;
import com.healthmarketscience.jackcess.Index;
import com.healthmarketscience.jackcess.Table;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/**
 * Read-only inventory of the public, non-CBI EPA Component 1 Access database.
 *
 * It exports table and field metadata plus Access row counts. It deliberately
 * does not export, print, sample, or transform any database row values.
 */
public final class EpaAccessInventory {
    private EpaAccessInventory() {}

    public static void main(String[] args) throws Exception {
        if (args.length != 2) {
            System.err.println("Usage: EpaAccessInventory <source.accdb> <output-directory>");
            System.exit(64);
        }

        Path source = Path.of(args[0]).toAbsolutePath().normalize();
        Path output = Path.of(args[1]).toAbsolutePath().normalize();

        if (!Files.isRegularFile(source)) {
            throw new IOException("Access source file does not exist: " + source);
        }
        Files.createDirectories(output);

        int tableCount = 0;
        int fieldCount = 0;
        int failedTables = 0;

        try (Database database = new DatabaseBuilder(source.toFile())
                .setReadOnly(true)
                .open();
             PrintWriter tablesOut = new PrintWriter(
                     Files.newBufferedWriter(output.resolve("table-inventory.csv"), StandardCharsets.UTF_8));
             PrintWriter fieldsOut = new PrintWriter(
                     Files.newBufferedWriter(output.resolve("field-inventory.csv"), StandardCharsets.UTF_8))) {

            tablesOut.println("table_name,row_count,column_count,index_count,hidden,row_count_status,error_class");
            fieldsOut.println("table_name,ordinal,column_name,access_data_type,sql_type,length,length_in_units,precision,scale,auto_number,calculated,hidden,append_only");

            List<String> tableNames = new ArrayList<>(database.getTableNames());
            Collections.sort(tableNames, String.CASE_INSENSITIVE_ORDER);

            for (String tableName : tableNames) {
                tableCount++;
                try {
                    Table table = database.getTable(tableName);
                    List<? extends Column> columns = table.getColumns();
                    int rowCount = table.getRowCount();
                    List<? extends Index> indexes = table.getIndexes();

                    tablesOut.println(csv(table.getName()) + "," + rowCount + "," + columns.size() + ","
                            + indexes.size() + "," + table.isHidden() + ",PASS,");
                    int ordinal = 1;
                    for (Column column : columns) {
                        fieldsOut.println(csv(table.getName()) + "," + ordinal + ","
                                + csv(column.getName()) + ","
                                + csv(column.getType().name()) + ","
                                + column.getSQLType() + ","
                                + column.getLength() + ","
                                + column.getLengthInUnits() + ","
                                + column.getPrecision() + ","
                                + column.getScale() + ","
                                + column.isAutoNumber() + ","
                                + column.isCalculated() + ","
                                + column.isHidden() + ","
                                + column.isAppendOnly());
                        ordinal++;
                        fieldCount++;
                    }
                } catch (Exception exception) {
                    failedTables++;
                    tablesOut.println(csv(tableName) + ",,,," + ",ERROR,"
                            + csv(exception.getClass().getSimpleName()));
                    System.err.println("Could not inventory table metadata for " + tableName
                            + ": " + exception.getClass().getSimpleName());
                }
            }

            tablesOut.flush();
            fieldsOut.flush();
        }

        System.out.println("EPA Component 1 schema inventory completed.");
        System.out.println("User tables discovered: " + tableCount);
        System.out.println("Field definitions exported: " + fieldCount);
        System.out.println("Tables with inventory errors: " + failedTables);
        System.out.println("No row values were exported.");

        if (tableCount == 0 || failedTables > 0) {
            System.exit(2);
        }
    }

    private static String csv(String value) {
        if (value == null) {
            return "";
        }
        return "\"" + value.replace("\"", "\"\"") + "\"";
    }
}