using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;
using System.Web.UI;
using System.Web.UI.WebControls;
using System.Data.SqlClient;


namespace LMS
{
    public partial class ViewUser : System.Web.UI.Page
    {
        SqlConnection conn = new SqlConnection(@"Data Source=.\SQLEXPRESS;AttachDbFilename=|DataDirectory|\book_master.mdf;Integrated Security=True;User Instance=True");
        protected void Page_Load(object sender, EventArgs e)
        {
            databind();
        }
        public void databind()
        {
            SqlCommand cmd = new SqlCommand("Select * from user_table",conn);
            conn.Open();
            SqlDataReader sdr = cmd.ExecuteReader();
            gvviewuser.DataSource = sdr;
            gvviewuser.DataBind();
            conn.Close();
            
        }

        protected void Button1_Click(object sender, EventArgs e)
        {
            Response.Redirect("Main.aspx");
        }
    }
}