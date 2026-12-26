import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.*;
import java.util.Base64;
import javax.imageio.*;
import javax.imageio.stream.MemoryCacheImageOutputStream;

/** Achica una captura y la escribe en el registro, partida en líneas. Uso: entrada nombre ancho x y w h (de 0 a 1). */
public class Achicar {
    public static void main(String[] a) throws Exception {
        BufferedImage s = ImageIO.read(new File(a[0]));
        int x = (int) (s.getWidth() * Double.parseDouble(a[3])), y = (int) (s.getHeight() * Double.parseDouble(a[4]));
        int w = (int) (s.getWidth() * Double.parseDouble(a[5])), h = (int) (s.getHeight() * Double.parseDouble(a[6]));
        int nw = Integer.parseInt(a[2]), nh = h * nw / w;
        BufferedImage o = new BufferedImage(nw, nh, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = o.createGraphics();
        g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BILINEAR);
        BufferedImage c = s.getSubimage(x, y, w, h);
        while (c.getWidth() > nw * 2) {
            BufferedImage half = new BufferedImage(c.getWidth() / 2, c.getHeight() / 2, BufferedImage.TYPE_INT_RGB);
            Graphics2D k = half.createGraphics();
            k.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BILINEAR);
            k.drawImage(c, 0, 0, half.getWidth(), half.getHeight(), null);
            c = half;
        }
        g.drawImage(c, 0, 0, nw, nh, null);
        ImageWriter iw = ImageIO.getImageWritersByFormatName("jpeg").next();
        ImageWriteParam p = iw.getDefaultWriteParam();
        p.setCompressionMode(ImageWriteParam.MODE_EXPLICIT);
        p.setCompressionQuality(0.8f);
        ByteArrayOutputStream b = new ByteArrayOutputStream();
        iw.setOutput(new MemoryCacheImageOutputStream(b));
        iw.write(null, new IIOImage(o, null, null), p);
        iw.dispose();
        String t = Base64.getEncoder().encodeToString(b.toByteArray());
        for (int i = 0; i < t.length(); i += 4000) System.out.println("IMG " + a[1] + " " + t.substring(i, Math.min(t.length(), i + 4000)));
        System.out.println("FIN " + a[1]);
    }
}
