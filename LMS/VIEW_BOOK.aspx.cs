using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;
using System.Web.UI;
using System.Web.UI.WebControls;
using System.Data.SqlClient;

namespace LMS
{
    public partial class VIEW_BOOK : System.Web.UI.Page
    {
        SqlConnection conn = new SqlConnection(@"Data Source=.\SQLEXPRESS;AttachDbFilename=|DataDirectory|\book_master.mdf;Integrated Security=True;User Instance=True");
        protected void Page_Load(object sender, EventArgs e)
        {
            datashow();
        }

        protected void Button1_Click(object sender, EventArgs e)
        {
            Response.Redirect("Main.aspx");
        }
        public void datashow() {
            SqlCommand cmd = new SqlCommand("Select * from Book_Master",conn);
            conn.Open();
            SqlDataReader sda = cmd.ExecuteReader();
            gvbookdata.DataSource = sda;
            gvbookdata.DataBind();
            conn.Close();
        }
    }
}