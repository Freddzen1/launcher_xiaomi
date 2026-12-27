package com.pocketpal;
public class AssistActivity extends prueba.Pantalla {
    @Override protected void onCreate(android.os.Bundle b) { super.onCreate(b); android.util.Log.i("prueba", "pregunta: " + getIntent().getStringExtra("question")); }
}
