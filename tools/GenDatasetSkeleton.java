// 生成 FineReport V11 数据集预览所需的 DBTableData Java 序列化骨架。
// 编译运行（把 $FINEREPORT_HOME 指向安装目录的本机路径）：
//   javac -nowarn -cp "$FINEREPORT_HOME/webapps/webroot/WEB-INF/lib/*" -d /tmp/fr11gen tools/GenDatasetSkeleton.java
//   java -cp "/tmp/fr11gen:$FINEREPORT_HOME/webapps/webroot/WEB-INF/lib/*" GenDatasetSkeleton
// 输出的 Base64 填入 src/frcli11/dataset_preview.py 的 _TABLE_DATA_SKELETON。
import com.fr.data.impl.DBTableData;
import com.fr.data.impl.NameDatabaseConnection;
import java.io.ByteArrayOutputStream;
import java.io.ObjectOutputStream;
import java.util.Base64;

public class GenDatasetSkeleton {
    public static void main(String[] args) throws Exception {
        DBTableData tableData = new DBTableData(
            new NameDatabaseConnection("@@FRCLI_CONN@@"),
            "@@FRCLI_SQL@@"
        );
        ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        try (ObjectOutputStream out = new ObjectOutputStream(buffer)) {
            out.writeObject(tableData);
        }
        System.out.println(Base64.getEncoder().encodeToString(buffer.toByteArray()));
    }
}
