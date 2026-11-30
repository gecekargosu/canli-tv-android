package com.cengiz.canlitv;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Shader;
import android.graphics.drawable.GradientDrawable;
import android.os.Handler;
import android.os.Looper;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;

/**
 * Telefon yatay 4 ekran görünümünde, sol/sağ kolon arasında kalan boşluğu
 * dolduran amfi (anfi) paneli.
 *
 * Dekoratif ama işlevli: canlı veri hızı, VU metre (akan trafik), pencere ses
 * düğmeleri ve o an oynayan kanalların listesi. Genişliği ekrana göre
 * MultiActivity tarafından hesaplanır; panel kalan boşluğu tam kapatır.
 */
public class AmpPanel extends LinearLayout {

    /** MultiActivity bu arayüzü uygular; panel veriyi buradan çeker. */
    public interface Host {
        int paneCount();

        String channelName(int i);

        boolean audioOn(int i);

        long bytes(int i);

        /** i. pencereyi tek sesli yapar (diğerleri kısılır). */
        void soloAudio(int i);

        /** Tüm pencerelerin sesini kapatır. */
        void muteAll();
    }

    private static final int ORANGE = Color.parseColor("#FF7A18");
    private static final int AMBER = Color.parseColor("#FFC46B");
    private static final int GREY = Color.parseColor("#8D97A8");
    private static final int WHITE = Color.parseColor("#F3F6FB");

    private final Host host;
    private final Handler ui = new Handler(Looper.getMainLooper());
    private final MeterView meter;
    private final GrilleView grille;
    private final TextView dataText;
    private final TextView[] rows = new TextView[4];
    private final TextView[] rowIcons = new TextView[4];
    private final TextView footer;
    private final long[] lastBytes = new long[4];
    private long lastAt = 0;
    private float smoothKbps = 0f;

    public AmpPanel(Context c, Host host) {
        super(c);
        this.host = host;
        setOrientation(VERTICAL);
        setGravity(Gravity.CENTER_HORIZONTAL);
        int pad = dip(9);
        setPadding(pad, dip(10), pad, dip(8));

        GradientDrawable bg = new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
                new int[]{Color.parseColor("#1B2129"), Color.parseColor("#0C1015")});
        bg.setCornerRadius(dip(18));
        bg.setStroke(dip(1), Color.parseColor("#2B3543"));
        setBackground(bg);

        // --- marka ---
        LinearLayout head = new LinearLayout(c);
        head.setOrientation(HORIZONTAL);
        head.setGravity(Gravity.CENTER);
        TextView dot = new TextView(c);
        dot.setText("●");
        dot.setTextSize(9);
        dot.setTextColor(ORANGE);
        head.addView(dot);
        TextView brand = new TextView(c);
        brand.setText("UMAY AMP");
        brand.setTextSize(9.5f);
        brand.setLetterSpacing(0.12f);
        brand.setTextColor(WHITE);
        brand.setTypeface(brand.getTypeface(), android.graphics.Typeface.BOLD);
        brand.setPadding(dip(4), 0, 0, 0);
        head.addView(brand);
        addView(head, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        // --- VU metre (akan trafik) ---
        meter = new MeterView(c);
        GradientDrawable mBg = new GradientDrawable();
        mBg.setColor(Color.parseColor("#0A0E13"));
        mBg.setCornerRadius(dip(8));
        mBg.setStroke(dip(1), Color.parseColor("#232B36"));
        meter.setBackground(mBg);
        LinearLayout.LayoutParams mlp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1.15f);
        mlp.topMargin = dip(7);
        addView(meter, mlp);

        // --- veri hızı ---
        dataText = new TextView(c);
        dataText.setTextSize(9.5f);
        dataText.setTextColor(AMBER);
        dataText.setGravity(Gravity.CENTER);
        dataText.setTypeface(android.graphics.Typeface.MONOSPACE);
        LinearLayout.LayoutParams dlp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        dlp.topMargin = dip(5);
        addView(dataText, dlp);

        // --- ana ses düğmeleri (yuvarlak knob) ---
        LinearLayout knobs = new LinearLayout(c);
        knobs.setOrientation(HORIZONTAL);
        knobs.setGravity(Gravity.CENTER);
        IconKnob on = new IconKnob(true, false);
        on.setOnClickListener(new OnClickListener() {
            @Override public void onClick(View v) { AmpPanel.this.host.soloAudio(0); }
        });
        IconKnob off = new IconKnob(false, true);
        off.setOnClickListener(new OnClickListener() {
            @Override public void onClick(View v) { AmpPanel.this.host.muteAll(); }
        });
        int ks = dip(38);
        LinearLayout.LayoutParams klp = new LinearLayout.LayoutParams(ks, ks);
        klp.rightMargin = dip(10);
        knobs.addView(on, klp);
        knobs.addView(off, new LinearLayout.LayoutParams(ks, ks));
        LinearLayout.LayoutParams klpRow = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        klpRow.topMargin = dip(8);
        addView(knobs, klpRow);

        // --- hoparlör ızgarası (dekoratif) ---
        grille = new GrilleView(c);
        LinearLayout.LayoutParams glp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 0.85f);
        glp.topMargin = dip(8);
        addView(grille, glp);

        // --- o an oynayan kanallar ---
        for (int i = 0; i < 4; i++) {
            final int k = i;
            LinearLayout row = new LinearLayout(c);
            row.setOrientation(HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            GradientDrawable rb = new GradientDrawable();
            rb.setColor(Color.parseColor("#161C25"));
            rb.setCornerRadius(dip(7));
            row.setBackground(rb);
            row.setPadding(dip(5), dip(3), dip(5), dip(3));
            row.setOnClickListener(new OnClickListener() {
                @Override public void onClick(View v) { AmpPanel.this.host.soloAudio(k); }
            });

            TextView num = new TextView(c);
            num.setText(String.valueOf(i + 1));
            num.setTextSize(8.5f);
            num.setTextColor(GREY);
            num.setTypeface(android.graphics.Typeface.MONOSPACE);
            row.addView(num);

            TextView name = new TextView(c);
            name.setTextSize(8.8f);
            name.setTextColor(WHITE);
            name.setSingleLine(true);
            name.setEllipsize(android.text.TextUtils.TruncateAt.END);
            LinearLayout.LayoutParams nlp = new LinearLayout.LayoutParams(0,
                    ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
            nlp.leftMargin = dip(4);
            row.addView(name, nlp);
            rows[i] = name;

            TextView icon = new TextView(c);
            icon.setTextSize(8.5f);
            icon.setTextColor(GREY);
            row.addView(icon);
            rowIcons[i] = icon;

            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            rlp.topMargin = dip(3);
            addView(row, rlp);
        }

        // --- alt bilgi ---
        footer = new TextView(c);
        footer.setTextSize(8f);
        footer.setTextColor(GREY);
        footer.setGravity(Gravity.CENTER);
        footer.setPadding(0, dip(7), 0, 0);
        addView(footer, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }

    /** Yuvarlak ses düğmesi (hoparlör ikonu panelde çizilir, emoji değil). */
    private class IconKnob extends View {
        private final boolean orange;
        private final boolean muted;
        private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final Paint line = new Paint(Paint.ANTI_ALIAS_FLAG);

        IconKnob(boolean orange, boolean muted) {
            super(AmpPanel.this.getContext());
            this.orange = orange;
            this.muted = muted;
            line.setStyle(Paint.Style.STROKE);
            line.setStrokeCap(Paint.Cap.ROUND);
            setClickable(true);
        }

        @Override
        protected void onDraw(Canvas c) {
            int w = getWidth(), h = getHeight();
            float cx = w / 2f, cy = h / 2f;
            float r = Math.min(w, h) / 2f;

            if (orange) {
                android.graphics.RadialGradient rg = new android.graphics.RadialGradient(
                        cx - r * 0.3f, cy - r * 0.4f, r * 1.25f,
                        new int[]{AMBER, ORANGE, Color.parseColor("#C85E07")},
                        new float[]{0f, 0.55f, 1f}, android.graphics.Shader.TileMode.CLAMP);
                p.setShader(rg);
            } else {
                p.setShader(null);
                p.setColor(Color.parseColor("#242C36"));
            }
            c.drawCircle(cx, cy, r, p);
            p.setShader(null);

            // ince çember
            line.setStrokeWidth(Math.max(1f, r * 0.06f));
            line.setColor(orange ? Color.parseColor("#FFC98F") : Color.parseColor("#3C4856"));
            c.drawCircle(cx, cy, r - line.getStrokeWidth() / 2f, line);

            // hoparlör gövdesi + koni
            int ink = orange ? Color.parseColor("#20140A") : Color.parseColor("#DCE2EA");
            p.setColor(ink);
            float u = r / 2.6f;
            RectF body = new RectF(cx - u, cy - u * 0.42f, cx - u * 0.28f, cy + u * 0.42f);
            c.drawRoundRect(body, u * 0.16f, u * 0.16f, p);
            android.graphics.Path cone = new android.graphics.Path();
            cone.moveTo(cx - u * 0.34f, cy - u * 0.42f);
            cone.lineTo(cx + u * 0.28f, cy - u * 0.92f);
            cone.lineTo(cx + u * 0.28f, cy + u * 0.92f);
            cone.lineTo(cx - u * 0.34f, cy + u * 0.42f);
            cone.close();
            c.drawPath(cone, p);

            if (muted) {
                line.setColor(orange ? Color.parseColor("#20140A") : Color.parseColor("#FF7A18"));
                line.setStrokeWidth(Math.max(1.2f, r * 0.10f));
                c.drawLine(cx + u * 0.45f, cy - u * 0.55f, cx + u * 1.05f, cy + u * 0.55f, line);
            } else {
                line.setColor(ink);
                line.setStrokeWidth(Math.max(1.2f, r * 0.09f));
                RectF a1 = new RectF(cx + u * 0.30f, cy - u * 0.62f, cx + u * 1.42f, cy + u * 0.62f);
                c.drawArc(a1, -52, 104, false, line);
                RectF a2 = new RectF(cx + u * 0.05f, cy - u * 1.02f, cx + u * 1.95f, cy + u * 1.02f);
                c.drawArc(a2, -48, 96, false, line);
            }
        }
    }

    private int dip(int v) {
        return Math.round(getResources().getDisplayMetrics().density * v);
    }

    @Override
    protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        lastAt = System.currentTimeMillis();
        for (int i = 0; i < 4; i++) lastBytes[i] = host.bytes(i);
        ui.post(tick);
    }

    @Override
    protected void onDetachedFromWindow() {
        ui.removeCallbacks(tick);
        super.onDetachedFromWindow();
    }

    private final Runnable tick = new Runnable() {
        @Override public void run() {
            long now = System.currentTimeMillis();
            long dt = Math.max(1, now - lastAt);
            long delta = 0;
            for (int i = 0; i < 4; i++) {
                long b = host.bytes(i);
                delta += Math.max(0, b - lastBytes[i]);
                lastBytes[i] = b;
            }
            lastAt = now;
            float kbps = (delta * 1000f / dt) / 1024f;   // KB/s
            smoothKbps = smoothKbps <= 0 ? kbps : (smoothKbps * 0.65f + kbps * 0.35f);

            // VU: hıza göre ölçek, küçük dalgalanma ile "canlı" his
            float base = Math.min(1f, smoothKbps / 420f);         // 420 KB/s = tam skala
            float[] lv = new float[10];
            for (int i = 0; i < lv.length; i++) {
                float wave = 0.72f + 0.28f * (float) Math.sin(now / 260.0 + i * 0.9);
                lv[i] = Math.min(1f, base * wave * (1f - i * 0.015f));
            }
            meter.setLevels(lv);
            dataText.setText(formatRate(smoothKbps));

            for (int i = 0; i < 4; i++) {
                boolean on = i < host.paneCount();
                rows[i].setVisibility(on ? VISIBLE : GONE);
                rowIcons[i].setVisibility(on ? VISIBLE : GONE);
                if (!on) continue;
                String n = host.channelName(i);
                if (!n.contentEquals(rows[i].getText())) rows[i].setText(n);
                boolean a = host.audioOn(i);
                rowIcons[i].setText(a ? "●" : "○");
                rowIcons[i].setTextColor(a ? ORANGE : GREY);
                rows[i].setTextColor(a ? WHITE : Color.parseColor("#B9C2CF"));
            }
            footer.setText(host.paneCount() + " KANAL · CANLI");
            ui.postDelayed(this, 220);
        }
    };

    private String formatRate(float kbps) {
        java.util.Locale tr = new java.util.Locale("tr", "TR");
        if (kbps >= 1024f) return String.format(tr, "↓ %.1f MB/s", kbps / 1024f);
        return String.format(tr, "↓ %d KB/s", Math.round(kbps));
    }

    // ---------------------------------------------------------------- VU metre
    private static class MeterView extends View {
        private final Paint bar = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final Paint peak = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final RectF r = new RectF();
        private float[] levels = new float[10];
        private Shader shader;

        MeterView(Context c) {
            super(c);
            peak.setColor(Color.parseColor("#F3F6FB"));
        }

        void setLevels(float[] lv) {
            levels = lv;
            invalidate();
        }

        @Override
        protected void onSizeChanged(int w, int h, int ow, int oh) {
            super.onSizeChanged(w, h, ow, oh);
            shader = new LinearGradient(0, h, 0, 0,
                    new int[]{Color.parseColor("#F2710A"), ORANGE, AMBER, Color.parseColor("#FFE0AE")},
                    null, Shader.TileMode.CLAMP);
            bar.setShader(shader);
        }

        @Override
        protected void onDraw(Canvas c) {
            int w = getWidth(), h = getHeight();
            if (w <= 0 || h <= 0) return;
            int n = levels.length;
            int segs = 4;
            float gap = Math.max(1.5f, w * 0.022f);
            float bw = (w - gap * (n - 1)) / n;
            float sh = h / (float) segs;
            for (int i = 0; i < n; i++) {
                float x = i * (bw + gap);
                float lit = levels[i] * segs;
                for (int s = 0; s < segs; s++) {
                    float top = h - (s + 1) * sh;
                    r.set(x, top + sh * 0.10f, x + bw, top + sh * 0.88f);
                    bar.setAlpha(s < lit ? 248 : 9);
                    c.drawRoundRect(r, bw * 0.34f, bw * 0.34f, bar);
                }
            }
        }
    }

    // ------------------------------------------------------- hoparlör ızgarası
    private static class GrilleView extends View {
        private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);

        GrilleView(Context c) {
            super(c);
            p.setColor(Color.parseColor("#242C37"));
        }

        @Override
        protected void onDraw(Canvas c) {
            int w = getWidth(), h = getHeight();
            if (w <= 0 || h <= 0) return;
            float step = Math.max(6f, w / 11f);
            float rad = Math.max(1f, step * 0.10f);
            for (float y = rad * 2.2f; y < h - rad; y += step) {
                for (float x = rad * 2.2f; x < w - rad; x += step) {
                    c.drawCircle(x, y, rad, p);
                }
            }
        }
    }
}
