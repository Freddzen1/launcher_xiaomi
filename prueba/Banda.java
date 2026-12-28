import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.*;
import java.nio.file.*;
import java.util.Base64;
import javax.imageio.*;
import javax.imageio.stream.MemoryCacheImageOutputStream;

/** Compara pedazos crudos de pantalla y los junta en una imagen. Uso: nombre ancho x0 x1 aumento salto archivos... */
public class Banda {
    public static void main(String[] a) throws Exception {
        int w = Integer.parseInt(a[1]), x0 = Integer.parseInt(a[2]), x1 = Integer.parseInt(a[3]), z = Integer.parseInt(a[4]), cada = Integer.parseInt(a[5]), n = a.length - 6;
        int cw = x1 - x0, ch = 0; int[][] f = new int[n][]; StringBuilder d = new StringBuilder();
        for (int i = 0; i < n; i++) {
            byte[] b = Files.readAllBytes(Paths.get(a[6 + i])); ch = b.length / 4 / w; f[i] = new int[cw * ch];
            for (int y = 0; y < ch; y++) for (int x = 0; x < cw; x++) { int p = (y * w + x + x0) * 4; f[i][y * cw + x] = (b[p] & 255) << 16 | (b[p + 1] & 255) << 8 | b[p + 2] & 255; }
            if (i > 0) { int c = 0; for (int k = 0; k < f[i].length; k++) { int p = f[i][k], q = f[i - 1][k]; if (Math.abs((p >> 16 & 255) - (q >> 16 & 255)) + Math.abs((p >> 8 & 255) - (q >> 8 & 255)) + Math.abs((p & 255) - (q & 255)) > 24) c++; } d.append(c).append(' '); }
        }
        System.out.println("CAMBIOS " + a[0] + " " + d.toString().trim());
        int m = (n + cada - 1) / cada, col = Math.min(m, 6), fil = (m + col - 1) / col;
        BufferedImage o = new BufferedImage(col * (cw * z + 6), fil * (ch * z + 6), BufferedImage.TYPE_INT_RGB);
        for (int i = 0; i < m; i++) for (int y = 0; y < ch * z; y++) for (int x = 0; x < cw * z; x++) o.setRGB(i % col * (cw * z + 6) + x, i / col * (ch * z + 6) + y, f[i * cada][y / z * cw + x / z]);
        ImageWriter iw = ImageIO.getImageWritersByFormatName("jpeg").next(); ImageWriteParam p = iw.getDefaultWriteParam();
        p.setCompressionMode(ImageWriteParam.MODE_EXPLICIT); p.setCompressionQuality(0.9f);
        ByteArrayOutputStream b = new ByteArrayOutputStream(); iw.setOutput(new MemoryCacheImageOutputStream(b)); iw.write(null, new IIOImage(o, null, null), p); iw.dispose();
        String t = Base64.getEncoder().encodeToString(b.toByteArray());
        for (int i = 0; i < t.length(); i += 4000) System.out.println("IMG " + a[0] + " " + t.substring(i, Math.min(t.length(), i + 4000)));
        System.out.println("FIN " + a[0]);
    }
}
